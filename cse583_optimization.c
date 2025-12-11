static int
optimize_cfg(cfg_builder *g, PyObject *consts, PyObject *const_cache, int firstlineno)
{
    assert(PyDict_CheckExact(const_cache));
    RETURN_IF_ERROR(check_cfg(g));
    RETURN_IF_ERROR(inline_small_or_no_lineno_blocks(g->g_entryblock));
    RETURN_IF_ERROR(remove_unreachable(g->g_entryblock));
    RETURN_IF_ERROR(resolve_line_numbers(g, firstlineno));
    RETURN_IF_ERROR(optimize_load_const(const_cache, g, consts));
    for (basicblock *b = g->g_entryblock; b != NULL; b = b->b_next) {
        RETURN_IF_ERROR(optimize_basic_block(const_cache, b, consts));
        RETURN_IF_ERROR(optimize_basic_block_cse583(const_cache, b, consts));
    }
    RETURN_IF_ERROR(remove_redundant_nops_and_pairs(g->g_entryblock));
    RETURN_IF_ERROR(remove_unreachable(g->g_entryblock));
    RETURN_IF_ERROR(remove_redundant_nops_and_jumps(g));
    assert(no_redundant_jumps(g));
    return SUCCESS;
}


static int
optimize_basic_block_cse583(PyObject *const_cache, basicblock *bb, PyObject *consts)
{    
    // cfg_instr nop;    
    for (int i = 0; i < bb->b_iused; i++) {
        cfg_instr *inst = &bb->b_instr[i];
        // cfg_instr *target;
        int opcode = inst->i_opcode;
        int oparg = inst->i_oparg;
      
        int nextopcode = i+1 < bb->b_iused ? bb->b_instr[i+1].i_opcode : 0;
        int nextoparg = i+1 < bb->b_iused ? bb->b_instr[i+1].i_oparg : 0;
        assert(!IS_ASSEMBLER_OPCODE(opcode));
        if (opcode == LOAD_SMALL_INT || opcode == LOAD_FAST) {
            int int_loaded = oparg;
            if (nextopcode == STORE_FAST) {    
                int location = nextoparg;
                for (int j = i + 2; j < bb->b_iused; j++) {
                    cfg_instr *lookahead_inst = &bb->b_instr[j];
                    int lookahead_opcode = lookahead_inst->i_opcode;
                    int lookahead_oparg = lookahead_inst->i_oparg;

                    // Check for stores that modify the propagated variable
                    if (lookahead_opcode == STORE_FAST && lookahead_oparg == location) {
                        break;
                    }
                    else if (lookahead_opcode == LOAD_FAST && lookahead_oparg == location) {
                        INSTR_SET_OP1(lookahead_inst, LOAD_SMALL_INT, int_loaded);                        
                    }
                }
            }
        }
        
    }

    return SUCCESS;
error:
    return ERROR;
}


static bool check_liveness_naive(basicblock *entryblock, basicblock *currentblock, int location)
{
    conservative = true

    for (basicblock *b = entryblock; b != NULL; b = b->b_next) {
        if (b == currentblock) {
            continue;
        } else {
            for (int i = 0; i < b->b_iused; i++) {
                instr = &b->b_instr[i];
                int opcode = instr->i_opcode;
                int oparg = inst->i_oparg;
                
                if (opcode == LOAD_FAST && oparg == location) {
                    return true;
                } else if (conservative) {
                    if (opcode == PRECALL || opcode == CALL || opcode == KW_NAMES || opcode == IMPORT_NAME || opcode == IMPORT_FROM || opcode == IMPORT_STAR || opcode == LOAD_BUILD_CLASS || opcode == LOAD_GLOBAL || opcode == LOAD_DEREF || opcode == GET_ITER || opcode == FOR_ITER || opcode == GET_AITER || opcode == GET_ANEXT || opcode == SEND || opcode == YIELD_FROM || opcode == YIELD_VALUE || opcode == AWAIT) {
                        return true;
                    }
                }
            }
        }
    }

    return false;
}

static int
optimize_basic_block_cse583_new(PyObject *const_cache, basicblock *bb, PyObject *consts, basicblock *entryblock)
{    
    // cfg_instr nop;    
    for (int i = 0; i < bb->b_iused; i++) {
        cfg_instr *inst = &bb->b_instr[i];        
        int opcode = inst->i_opcode;
        int oparg = inst->i_oparg;
        
        int nextopcode = i+1 < bb->b_iused ? bb->b_instr[i+1].i_opcode : 0;
        int nextoparg = i+1 < bb->b_iused ? bb->b_instr[i+1].i_oparg : 0;
        assert(!IS_ASSEMBLER_OPCODE(opcode));
        if (opcode == LOAD_SMALL_INT || opcode == LOAD_FAST) {
            int int_loaded = oparg;
            if (nextopcode == STORE_FAST) {    
                int location = nextoparg;

                bool live_naive = check_liveness_naive(entryblock, bb, location);
                
                for (int j = i + 2; j < bb->b_iused; j++) {
                    cfg_instr *lookahead_inst = &bb->b_instr[j];
                    int lookahead_opcode = lookahead_inst->i_opcode;
                    int lookahead_oparg = lookahead_inst->i_oparg;
                    
                    // Check for stores that modify the propagated variable
                    if (lookahead_opcode == STORE_FAST && lookahead_oparg == location) {
                        break;
                    }
                    else if (lookahead_opcode == PRECALL || lookahead_opcode == CALL || lookahead_opcode == KW_NAMES || lookahead_opcode == IMPORT_NAME || lookahead_opcode == IMPORT_FROM || lookahead_opcode == IMPORT_STAR || lookahead_opcode == LOAD_BUILD_CLASS || lookahead_opcode == LOAD_GLOBAL || lookahead_opcode == LOAD_DEREF || lookahead_opcode == GET_ITER || lookahead_opcode == FOR_ITER || lookahead_opcode == GET_AITER || lookahead_opcode == GET_ANEXT || lookahead_opcode == SEND || lookahead_opcode == YIELD_FROM || lookahead_opcode == YIELD_VALUE || lookahead_opcode == AWAIT) {
                        live_naive = true;
                        break;
                    }
                    else if (lookahead_opcode == LOAD_FAST && lookahead_oparg == location) {
                        INSTR_SET_OP1(lookahead_inst, LOAD_SMALL_INT, int_loaded);
                    }
                }

                if (!live_naive) {
                    INSTR_SET_OP0(inst, NOP);
                    INSTR_SET_OP0(&bb->b_instr[i+1], NOP);
                }
            }
        }

    }

    return SUCCESS;
error:
    return ERROR;
}