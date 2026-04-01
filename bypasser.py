int64_t sub_140001000()
{
    int64_t* rax = operator new(0x50);
    *rax = rax;
    rax[1] = rax;
    data_1400218d8 = rax;
    __builtin_memset(&data_1400218e8, 0, 0x18);
    data_140021900 = 7;
    data_140021908 = 8;
    data_1400218d0 = 0x3f800000;
    sub_14000ffb0(&data_1400218e8, 0x10, rax);
    /* tailcall */
    return atexit(Concurrency::details::xb23c4834::_Task_cv::operator[]::_Task_cv::);
}

int64_t sub_140001080()
{
    int64_t* rax = operator new(0x18);
    int64_t* arg_8 = rax;
    
    if (rax)
        rax = sub_140005df0(rax, 0x10000, 0);
    
    data_140021010 = rax;
    data_140021018 = rax;
    /* tailcall */
    return atexit(sub_140016150);
}

int64_t sub_1400010d0()
{
    /* tailcall */
    return atexit(sub_140016160);
}

int64_t sub_1400010dc()
{
    /* tailcall */
    return atexit(sub_1400161d4);
}

char* sub_1400010f0(char* arg1, int64_t arg2, int64_t arg3)
{
    void* rsi = nullptr;
    int64_t* rbx = arg1;
    __builtin_memset(arg1, 0, 0x20);
    
    if (arg2 == arg3)
    {
        *(arg1 + 0x18) = 0xf;
        *arg1 = 0;
        return arg1;
    }
    
    char* rdi_1 = arg3 - arg2;
    int64_t rbp = 0x7fffffffffffffff;
    
    if (rdi_1 > 0x7fffffffffffffff)
    {
        sub_140010920();
        /* no return */
    }
    
    if (rdi_1 <= 0xf)
    {
        *(arg1 + 0x10) = rdi_1;
        *(arg1 + 0x18) = 0xf;
        memcpy(arg1, arg2, rdi_1);
        *(rdi_1 + rbx) = 0;
        return rbx;
    }
    
    int64_t rax_3 = rdi_1 | 0xf;
    uint64_t rax_4;
    
    if (rax_3 <= 0x7fffffffffffffff)
    {
        rbp = rax_3;
        
        if (rax_3 < 0x16)
            rbp = 0x16;
        
        if (rbp != -1)
        {
            if (rbp + 1 >= 0x1000)
            {
                rax_4 = rbp + 0x28;
                
                if (rax_4 > rbp + 1)
                    goto label_14000118d;
                
                stdext::threads::_Throw_lock_error();
                /* no return */
            }
            
            rsi = operator new(rbp + 1);
        }
    }
    else
    {
        rax_4 = -0x7fffffffffffffd9;
    label_14000118d:
        int64_t rax_5 = operator new(rax_4);
        
        if (!rax_5)
            trap(0xd);
        
        rsi = (rax_5 + 0x27) & 0xffffffffffffffe0;
        *(rsi - 8) = rax_5;
    }
    *rbx = rsi;
    rbx[2] = rdi_1;
    rbx[3] = rbp;
    memcpy(rsi, arg2, rdi_1);
    *(rdi_1 + rsi) = 0;
    return rbx;
}

int64_t* sub_140001220(int32_t* arg1, int64_t* arg2, int32_t* arg3)
{
    if (*(arg1 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
    
    *arg2 = *(arg1 + 8) & 0xffffffffffff;
    
    while (true)
    {
        if (*(arg1 + 0xe) != 3)
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
        
        int32_t* rbx_1 = *arg2;
        
        if (rbx_1 == (*arg1 << 5) + (*(arg1 + 8) & 0xffffffffffff))
            return arg2;
        
        if (!(*(arg3 + 0xe) & 0x400))
            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x9a4);
        
        int16_t rcx_3 = *(rbx_1 + 0xe);
        
        if (!(0x400 & rcx_3))
        {
            _wassert(u"rhs.IsString()", u".\rapidjson\include\rapidjson/document.h", 0x9a5);
            rcx_3 = *(rbx_1 + 0xe);
        }
        
        if (!(*(arg3 + 0xe) & 0x400))
        {
            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x742);
            rcx_3 = *(rbx_1 + 0xe);
        }
        
        int32_t rdi_1;
        
        if (!(*(arg3 + 0xe) & 0x1000))
            rdi_1 = *arg3;
        else
            rdi_1 = 0xd - *(arg3 + 0xd);
        
        if (!(0x400 & rcx_3))
            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x742);
        
        int32_t rcx_4;
        
        if (!(*(rbx_1 + 0xe) & 0x1000))
            rcx_4 = *rbx_1;
        else
            rcx_4 = 0xd - *(rbx_1 + 0xd);
        
        if (rdi_1 == rcx_4)
        {
            void* buffer1 = sub_140008c70(arg3);
            void* buffer2 = sub_140008c70(rbx_1);
            
            if (buffer1 == buffer2)
                return arg2;
            
            if (!memcmp(buffer1, buffer2, rdi_1))
                return arg2;
        }
        
        *arg2 += 0x20;
    }
}

int64_t sub_1400013f0(int64_t* arg1, int32_t arg2)
{
    int32_t rbx = arg2;
    int64_t* rdi = arg1;
    
    if (arg2 > 0x7f)
    {
        uint8_t rdx;
        
        if (arg2 > 0x7ff)
        {
            uint8_t rdx_1;
            
            if (rbx > 0xffff)
            {
                if (rbx > 0x10ffff)
                    _wassert(u"codepoint <= 0x10FFFF", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\e", 
                        0x73);
                
                sub_14000c8a0(rdi, rbx >> 0x12 | 0xf0);
                arg1 = rdi;
                rdx_1 = (rbx >> 0xc & 0x3f) | 0x80;
            }
            else
                rdx_1 = arg2 >> 0xc | 0xe0;
            
            sub_14000c8a0(arg1, rdx_1);
            arg1 = rdi;
            rdx = (rbx >> 6 & 0x3f) | 0x80;
        }
        else
            rdx = arg2 >> 6 | 0xc0;
        
        sub_14000c8a0(arg1, rdx);
        rbx &= 0x3f;
        rbx |= 0x80;
    }
    
    /* tailcall */
    return sub_14000c8a0(rdi, rbx);
}

int128_t* sub_1400014a0(void* arg1, int64_t* arg2, void* arg3)
{
    if (**arg2 != 0x5b)
        _wassert(u"is.Peek() == '['", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
            0x329);
    
    *arg2 += 1;
    int128_t* rax_1 = sub_140004550(arg3 + 0x20, 1);
    *rax_1 = {0};
    *(rax_1 + 0xe) = 4;
    char* rdx = *arg2;
    int128_t* rax_2 = arg2[1];
    
    while (true)
    {
        int64_t rcx_1 = *rdx;
        
        if (rcx_1 > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rcx_1))
            break;
        
        rdx = &rdx[1];
    }
    
    *arg2 = rdx;
    arg2[1] = rax_2;
    
    if (!*(arg1 + 0x30))
    {
        if (*rdx != 0x5d)
        {
            int32_t rsi_1 = 0;
            rax_2 = sub_140003c40(arg1, arg2, arg3);
            
            if (!*(arg1 + 0x30))
            {
                while (true)
                {
                    char* rdx_2 = *arg2;
                    rax_2 = arg2[1];
                    
                    while (true)
                    {
                        int64_t rcx_4 = *rdx_2;
                        
                        if (rcx_4 > 0x20)
                            break;
                        
                        if (!TEST_BITQ(0x100002600, rcx_4))
                            break;
                        
                        rdx_2 = &rdx_2[1];
                    }
                    
                    *arg2 = rdx_2;
                    arg2[1] = rax_2;
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    char rax_6 = *rdx_2;
                    rsi_1 += 1;
                    
                    if (rax_6 != 0x2c)
                    {
                        if (rax_6 != 0x5d)
                        {
                            rax_2 = rdx_2 - arg2[1];
                            *(arg1 + 0x30) = 7;
                            *(arg1 + 0x38) = rax_2;
                        }
                        else
                        {
                            *arg2 = &rdx_2[1];
                            rax_2 = sub_140007fc0(arg3, rsi_1);
                            
                            if (!rax_2)
                            {
                                if (*(arg1 + 0x30))
                                    _wassert(u"!HasParseError()", 
                                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                    "apidjson\reader.h", 
                                        0x346);
                                
                                rax_2 = *arg2 - arg2[1];
                                *(arg1 + 0x30) = 0x10;
                                *(arg1 + 0x38) = rax_2;
                            }
                        }
                        
                        break;
                    }
                    
                    char* rcx_5 = &rdx_2[1];
                    *arg2 = rcx_5;
                    
                    while (true)
                    {
                        rax_2 = *rcx_5;
                        
                        if (rax_2 > 0x20)
                            break;
                        
                        if (!TEST_BITQ(0x100002600, rax_2))
                            break;
                        
                        rcx_5 = &rcx_5[1];
                    }
                    
                    *arg2 = rcx_5;
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    int128_t* rax_7 = sub_140003c40(arg1, arg2, arg3);
                    
                    if (*(arg1 + 0x30))
                        return rax_7;
                }
            }
        }
        else
        {
            *arg2 = &rdx[1];
            rax_2 = sub_140007fc0(arg3, 0);
            
            if (!rax_2)
            {
                if (*(arg1 + 0x30))
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x334);
                
                int64_t rax_5 = *arg2 - arg2[1];
                *(arg1 + 0x38) = rax_5;
                *(arg1 + 0x30) = 0x10;
                return rax_5;
            }
        }
    }
    
    return rax_2;
}

char* sub_140001690(void* arg1, int64_t* arg2, void* arg3)
{
    if (*arg2[4] != 0x5b)
        _wassert(u"is.Peek() == '['", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
            0x329);
    
    sub_14000c9d0(arg2);
    int128_t* rax_1 = sub_140004550(arg3 + 0x20, 1);
    *rax_1 = {0};
    *(rax_1 + 0xe) = 4;
    char* rax_2;
    int64_t rcx_2;
    
    while (true)
    {
        rax_2 = arg2[4];
        rcx_2 = *rax_2;
        
        if (rcx_2 > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rcx_2))
            break;
        
        sub_14000c9d0(arg2);
    }
    
    if (!*(arg1 + 0x30))
    {
        if (rcx_2 != 0x5d)
        {
            rax_2 = sub_140004090(arg1, arg2, arg3);
            
            if (!*(arg1 + 0x30))
            {
                int32_t rsi_1 = 0;
                
                while (true)
                {
                    rax_2 = arg2[4];
                    int64_t rcx_7 = *rax_2;
                    
                    if (rcx_7 <= 0x20 && TEST_BITQ(0x100002600, rcx_7))
                    {
                        sub_14000c9d0(arg2);
                        continue;
                    }
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    rsi_1 += 1;
                    
                    if (rcx_7 != 0x2c)
                    {
                        if (rcx_7 != 0x5d)
                        {
                            void* rcx_16 = arg2[6] - arg2[1] + rax_2;
                            *(arg1 + 0x30) = 7;
                            *(arg1 + 0x38) = rcx_16;
                        }
                        else
                        {
                            sub_14000c9d0(arg2);
                            rax_2 = sub_140007fc0(arg3, rsi_1);
                            
                            if (!rax_2)
                            {
                                if (*(arg1 + 0x30))
                                    rax_2 = _wassert(u"!HasParseError()", 
                                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                    "apidjson\reader.h", 
                                        0x346);
                                
                                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                                *(arg1 + 0x30) = 0x10;
                                return rax_2;
                            }
                        }
                        
                        break;
                    }
                    
                    int64_t rcx_10;
                    
                    do
                    {
                        sub_14000c9d0(arg2);
                        rax_2 = arg2[4];
                        rcx_10 = *rax_2;
                        
                        if (rcx_10 > 0x20)
                            break;
                    } while (TEST_BITQ(0x100002600, rcx_10));
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    char* rax_3 = sub_140004090(arg1, arg2, arg3);
                    
                    if (*(arg1 + 0x30))
                        return rax_3;
                }
            }
        }
        else
        {
            sub_14000c9d0(arg2);
            rax_2 = sub_140007fc0(arg3, 0);
            
            if (!rax_2)
            {
                if (*(arg1 + 0x30))
                    rax_2 = _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x334);
                
                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                *(arg1 + 0x30) = 0x10;
            }
        }
    }
    
    return rax_2;
}

int64_t sub_1400018a0(void* arg1, int64_t* arg2, int64_t arg3)
{
    int32_t result = 0;
    
    for (int32_t i = 0; i < 4; )
    {
        char* r11_1 = *arg2;
        int32_t r9_1 = *r11_1;
        int32_t rax_1 = (result << 4) + r9_1;
        
        if (r9_1 - 0x30 <= 9)
            result = rax_1 - 0x30;
        else if (r9_1 - 0x41 > 5)
        {
            r9_1 -= 0x61;
            
            if (r9_1 > 5)
            {
                if (*(arg1 + 0x30))
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x397);
                
                *(arg1 + 0x30) = 8;
                *(arg1 + 0x38) = arg3;
                return 0;
            }
            
            result = rax_1 - 0x57;
        }
        else
            result = rax_1 - 0x37;
        
        i += 1;
        *arg2 = &r11_1[1];
    }
    
    return result;
}

uint64_t sub_140001950(void* arg1, int64_t* arg2, int64_t arg3)
{
    int32_t rbx = 0;
    
    for (int32_t i = 0; i < 4; i += 1)
    {
        int32_t r9_1 = *arg2[4];
        int32_t rbx_2 = (rbx << 4) + r9_1;
        
        if (r9_1 - 0x30 <= 9)
            rbx = rbx_2 - 0x30;
        else if (r9_1 - 0x41 > 5)
        {
            r9_1 -= 0x61;
            
            if (r9_1 > 5)
            {
                if (*(arg1 + 0x30))
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x397);
                
                *(arg1 + 0x30) = 8;
                *(arg1 + 0x38) = arg3;
                return 0;
            }
            
            rbx = rbx_2 - 0x57;
        }
        else
            rbx = rbx_2 - 0x37;
        
        sub_14000c9d0(arg2);
    }
    
    return rbx;
}

int64_t sub_140001a00(void* arg1, int64_t* arg2, void* arg3)
{
    uint128_t zmm6;
    uint128_t var_48 = zmm6;
    void* r11 = arg3;
    char* r13 = *arg2;
    char* rbx = r13;
    int64_t result_1 = arg2[1];
    int64_t result = result_1;
    int64_t result_2 = result_1;
    int64_t* var_58 = arg2;
    char r8 = *r13;
    char var_78 = r8;
    char rcx;
    char* rsi;
    
    if (r8 != 0x2d)
    {
        rsi = r13;
        rcx = r8;
    }
    else
    {
        rbx = &r13[1];
        rsi = rbx;
        rcx = *rbx;
    }
    
    int64_t rdi = 0;
    char r9 = 0;
    char arg_20 = 0;
    int32_t rdx = 0;
    int32_t* rdi_1;
    uint64_t r14_1;
    
    if (rcx != 0x30)
    {
        if (rcx - 0x31 <= 8)
        {
            rbx = &rsi[1];
            char* var_68_2 = rbx;
            r14_1 = rcx - 0x30;
            
            if (r8 != 0x2d)
            {
                if (*rbx >= 0x30)
                {
                    while (true)
                    {
                        int32_t rax_3 = *rbx;
                        
                        if (rax_3 > 0x39)
                            goto label_140001b2c;
                        
                        if (r14_1 >= 0x19999999)
                        {
                            if (r14_1 != 0x19999999)
                                break;
                            
                            if (rax_3 > 0x35)
                                break;
                        }
                        
                        rbx = &rbx[1];
                        char* var_68_4 = rbx;
                        r14_1 = rax_3 + ((r14_1 * 5 - 0x18) << 1);
                        rdx += 1;
                        
                        if (*rbx < 0x30)
                            goto label_140001b2c;
                    }
                    
                label_140001b1b:
                    r9 = 1;
                    arg_20 = 1;
                    rdi = r14_1;
                }
            }
            else if (*rbx >= 0x30)
            {
                while (true)
                {
                    int32_t rax_2 = *rbx;
                    
                    if (rax_2 > 0x39)
                        goto label_140001b2c;
                    
                    if (r14_1 >= 0xccccccc)
                    {
                        if (r14_1 != 0xccccccc)
                            break;
                        
                        if (rax_2 > 0x38)
                            break;
                    }
                    
                    rbx = &rbx[1];
                    char* var_68_3 = rbx;
                    r14_1 = rax_2 + ((r14_1 * 5 - 0x18) << 1);
                    rdx += 1;
                    
                    if (*rbx < 0x30)
                        goto label_140001b2c;
                }
                
                goto label_140001b1b;
            }
            
            goto label_140001b2c;
        }
        
        rdi_1 = arg1 + 0x30;
        
        if (*rdi_1)
        {
            _wassert(u"!HasParseError()", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                0x60c);
            result_1 = result;
        }
        
        *rdi_1 = 3;
        *(rdi_1 + 8) = rsi - result_1;
    }
    else
    {
        r14_1 = 0;
        rbx = &rsi[1];
        char* var_68_1 = rbx;
    label_140001b2c:
        zmm6 = {0};
        int64_t r12;
        r12 = 0;
        int64_t zmm1 = 0x4024000000000000;
        
        if (r9)
        {
            if (r8 != 0x2d)
            {
                if (*rbx >= 0x30)
                {
                    while (true)
                    {
                        int32_t rax_6 = *rbx;
                        
                        if (rax_6 > 0x39)
                            goto label_140001c38;
                        
                        if (rdi >= 0x1999999999999999)
                        {
                            if (rdi != 0x1999999999999999)
                                break;
                            
                            if (rax_6 > 0x35)
                                break;
                        }
                        
                        rbx = &rbx[1];
                        char* var_68_6 = rbx;
                        rdi = rax_6 - 0x30 + rdi * 0xa;
                        rdx += 1;
                        
                        if (*rbx < 0x30)
                            goto label_140001c38;
                    }
                    
                label_140001be5:
                    r12 = 1;
                    
                    if (rdi < 0)
                    {
                        zmm6 = rdi >> 1 | (rdi & 1);
                        zmm6 = zmm6 + zmm6;
                    }
                    else
                        zmm6 = rdi;
                    
                    while (*rbx >= 0x30)
                    {
                        int32_t rax_11 = *rbx;
                        
                        if (rax_11 > 0x39)
                            break;
                        
                        rbx = &rbx[1];
                        char* var_68_7 = rbx;
                        zmm6 = zmm6 * zmm1;
                        zmm6 = zmm6 + _mm_cvtepi32_pd(rax_11 - 0x30);
                    }
                }
            }
            else if (*rbx >= 0x30)
            {
                while (true)
                {
                    int32_t rax_4 = *rbx;
                    
                    if (rax_4 > 0x39)
                        goto label_140001c38;
                    
                    if (rdi >= 0xccccccccccccccc)
                    {
                        if (rdi != 0xccccccccccccccc)
                            break;
                        
                        if (rax_4 > 0x38)
                            break;
                    }
                    
                    rbx = &rbx[1];
                    char* var_68_5 = rbx;
                    rdi = rax_4 - 0x30 + rdi * 0xa;
                    rdx += 1;
                    
                    if (*rbx < 0x30)
                        goto label_140001c38;
                }
                
                goto label_140001be5;
            }
        }
        
    label_140001c38:
        int32_t rbp_1 = 0;
        
        if (*rbx != 0x2e)
        {
        label_140001d1d:
            void* r13_1 = r13 - result_1;
            char rax_23 = *rbx;
            uint64_t rsi_3;
            
            if (rax_23 == 0x65 || rax_23 == 0x45)
            {
                rbx = &rbx[1];
                char* rsi_1 = rbx;
                
                if (!r12)
                {
                    int64_t rcx_9 = rdi;
                    
                    if (!r9)
                        rcx_9 = r14_1;
                    
                    if (rcx_9 < 0)
                    {
                        zmm6 = rcx_9 >> 1 | (rcx_9 & 1);
                        zmm6 = zmm6 + zmm6;
                    }
                    else
                        zmm6 = rcx_9;
                    
                    r12 = 1;
                }
                
                rdx = 0;
                char rcx_12 = *rsi_1;
                
                if (rcx_12 == 0x2b)
                    goto label_140001db3;
                
                if (rcx_12 == 0x2d)
                {
                    rdx = 1;
                label_140001db3:
                    rbx = &rsi_1[1];
                    rcx_12 = *rbx;
                    rsi_1 = rbx;
                }
                
                if (rcx_12 - 0x30 <= 9)
                {
                    rbx = &rsi_1[1];
                    char* var_68_11 = rbx;
                    rsi_3 = rcx_12 - 0x30;
                    
                    if (rdx)
                    {
                        if (rbp_1 > 0)
                        {
                            _wassert(u"expFrac <= 0", 
                                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson"
                            "eader.h", 
                                0x677);
                            r8 = var_78;
                            r9 = arg_20;
                            r11 = arg3;
                        }
                        
                        while (*rbx >= 0x30)
                        {
                            int32_t rax_31 = *rbx;
                            
                            if (rax_31 > 0x39)
                                break;
                            
                            rbx = &rbx[1];
                            char* var_68_12 = rbx;
                            rsi_3 = rax_31 + ((rsi_3 * 5 - 0x18) << 1);
                            
                            if (rsi_3 > (rbp_1 + 0x7ffffff7) / 0xa)
                            {
                                while (true)
                                {
                                    if (*rbx < 0x30)
                                        goto label_140001e69;
                                    
                                    if (*rbx > 0x39)
                                        break;
                                    
                                    rbx = &rbx[1];
                                    char* var_68_13 = rbx;
                                }
                            }
                        }
                        
                    label_140001e69:
                        rsi_3 = -(rsi_3);
                    }
                    else
                    {
                        while (*rbx >= 0x30)
                        {
                            int32_t rax_33 = *rbx;
                            
                            if (rax_33 > 0x39)
                                break;
                            
                            rbx = &rbx[1];
                            char* var_68_14 = rbx;
                            rsi_3 = rax_33 + ((rsi_3 * 5 - 0x18) << 1);
                            
                            if (rsi_3 > 0x134 - rbp_1)
                            {
                                if (*(arg1 + 0x30))
                                    _wassert(u"!HasParseError()", 
                                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                    "apidjson\reader.h", 
                                        0x687);
                                
                                goto label_140001ec8;
                            }
                        }
                    }
                    
                    goto label_140001f15;
                }
                
                if (*(arg1 + 0x30))
                {
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x68c);
                    result_1 = result;
                }
                
                *(arg1 + 0x30) = 0xf;
                *(arg1 + 0x38) = rsi_1 - result_1;
            }
            else
            {
                rsi_3 = 0;
            label_140001f15:
                
                if (!r12)
                {
                    char rax_36;
                    
                    if (!r9)
                    {
                        if (r8 != 0x2d)
                            rax_36 = sub_14000da20(r11, r14_1);
                        else
                            rax_36 = sub_14000a030(r11, -(r14_1));
                    }
                    else if (r8 != 0x2d)
                        rax_36 = sub_14000d9b0(r11, rdi);
                    else
                        rax_36 = sub_140009fb0(r11, -(rdi));
                    
                    if (!rax_36)
                    {
                        if (*(arg1 + 0x30))
                            _wassert(u"!HasParseError()", 
                                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson"
                            "eader.h", 
                                0x6d3);
                        
                        *(arg1 + 0x30) = 0x10;
                        *(arg1 + 0x38) = r13_1;
                    }
                }
                else
                {
                    int32_t rax_34 = rsi_3 + rbp_1;
                    
                    if (rax_34 < 0xfffffecc)
                        zmm6 = zmm6 / 1e+308;
                    
                    int32_t rdx_5 = rax_34 + 0x134;
                    
                    if (rax_34 >= 0xfffffecc)
                        rdx_5 = rax_34;
                    
                    uint128_t zmm0_1 = sub_140008930(zmm6, rdx_5);
                    zmm6 = zmm0_1;
                    
                    if (zmm0_1 <= 1.7976931348623157e+308)
                    {
                        if (var_78 == 0x2d)
                            zmm6 ^= data_14001a400;
                        
                        uint64_t* rax_35 = sub_140004550(arg3 + 0x20, 1);
                        *rax_35 = {0};
                        *rax_35 = zmm6;
                        *(rax_35 + 0xe) = 0x216;
                    }
                    else if (!*(arg1 + 0x30))
                    {
                    label_140001ec8:
                        *(arg1 + 0x30) = 0xd;
                        *(arg1 + 0x38) = r13_1;
                    }
                    else
                    {
                        _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x6bb);
                        *(arg1 + 0x30) = 0xd;
                        *(arg1 + 0x38) = r13_1;
                    }
                }
            }
        }
        else
        {
            rbx = &rbx[1];
            char* var_68_8 = rbx;
            
            if (*rbx - 0x30 <= 9)
            {
                if (!r12)
                {
                    uint64_t rax_14 = r14_1;
                    
                    if (r9)
                        rax_14 = rdi;
                    
                    rdi = rax_14;
                    
                    while (*rbx >= 0x30)
                    {
                        int32_t rax_15 = *rbx;
                        
                        if (rax_15 > 0x39)
                            break;
                        
                        if (rdi > 0x1fffffffffffff)
                            break;
                        
                        rbx = &rbx[1];
                        char* var_68_9 = rbx;
                        rdi = rax_15 - 0x30 + rdi * 0xa;
                        rbp_1 -= 1;
                        int32_t rax_17 = rdx + 1;
                        
                        if (!rdi)
                            rax_17 = rdx;
                        
                        rdx = rax_17;
                    }
                    
                    if (rdi < 0)
                    {
                        zmm6 = rdi >> 1 | (rdi & 1);
                        zmm6 = zmm6 + zmm6;
                    }
                    else
                        zmm6 = rdi;
                    
                    r12 = 1;
                }
                
                while (*rbx >= 0x30)
                {
                    int32_t rax_20 = *rbx;
                    
                    if (rax_20 > 0x39)
                        break;
                    
                    rbx = &rbx[1];
                    char* var_68_10 = rbx;
                    
                    if (rdx < 0x11)
                    {
                        zmm6 = zmm6 * zmm1;
                        uint128_t zmm0;
                        zmm0 = _mm_cvtepi32_pd(rax_20 - 0x30) + zmm6;
                        zmm6 = zmm0;
                        rbp_1 -= 1;
                        int32_t rax_22 = rdx + 1;
                        
                        if (zmm0 <= 0.0)
                            rax_22 = rdx;
                        
                        rdx = rax_22;
                    }
                }
                
                goto label_140001d1d;
            }
            
            rdi_1 = arg1 + 0x30;
            
            if (*rdi_1)
            {
                _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x637);
                result_1 = result;
            }
            
            *rdi_1 = 0xe;
            *(rdi_1 + 8) = rbx - result_1;
        }
    }
    *arg2 = rbx;
    arg2[1] = result;
    return result;
}

uint64_t sub_1400020a0(void* arg1, int64_t* arg2, void* arg3)
{
    int64_t rax = arg2[6];
    void* rbp = arg1;
    int64_t rcx = arg2[4];
    int64_t rax_1 = arg2[1];
    int64_t r12;
    
    if (*rcx != 0x2d)
        r12 = 0;
    else
    {
        sub_14000c9d0(arg2);
        r12 = 1;
    }
    
    int64_t r13;
    r13 = 0;
    uint128_t zmm8 = 0x4024000000000000;
    uint64_t r14 = 0;
    int32_t rsi = 0;
    uint128_t zmm6;
    uint128_t var_58 = zmm6;
    int32_t rdi = *arg2[4];
    char arg_20 = r12;
    int128_t zmm7;
    int128_t var_68 = zmm7;
    char arg_10 = 0;
    uint64_t result;
    char* rcx_3;
    int64_t rcx_32;
    int32_t r15_1;
    
    if (rdi != 0x30)
    {
        result = rdi - 0x31;
        
        if (result <= 8)
        {
            sub_14000c9d0(arg2);
            rcx_3 = arg2[4];
            r15_1 = rdi - 0x30;
            char rdi_1 = *rcx_3;
            
            if (!r12)
            {
                if (rdi_1 >= 0x30)
                {
                    while (true)
                    {
                        if (rdi_1 > 0x39)
                            goto label_140002216;
                        
                        if (r15_1 >= 0x19999999)
                        {
                            if (r15_1 != 0x19999999)
                                break;
                            
                            if (rdi_1 > 0x35)
                                break;
                        }
                        
                        sub_14000c9d0(arg2);
                        rsi += 1;
                        r15_1 = rdi_1 + ((r15_1 + ((r15_1 - 6) << 2)) << 1);
                        rcx_3 = arg2[4];
                        rdi_1 = *rcx_3;
                        
                        if (rdi_1 < 0x30)
                            goto label_140002216;
                    }
                    
                    r13 = 1;
                    r14 = r15_1;
                }
            }
            else if (rdi_1 >= 0x30)
            {
                while (true)
                {
                    if (rdi_1 > 0x39)
                        goto label_140002216;
                    
                    if (r15_1 >= 0xccccccc)
                    {
                        if (r15_1 != 0xccccccc)
                            break;
                        
                        if (rdi_1 > 0x38)
                            break;
                    }
                    
                    sub_14000c9d0(arg2);
                    rsi += 1;
                    r15_1 = rdi_1 + ((r15_1 + ((r15_1 - 6) << 2)) << 1);
                    rcx_3 = arg2[4];
                    rdi_1 = *rcx_3;
                    
                    if (rdi_1 < 0x30)
                        goto label_140002216;
                }
                
                r13 = 1;
                r14 = r15_1;
            }
            
        label_140002216:
            r12 = 0;
            arg_10 = r13;
            zmm7 = {0};
            zmm6 = {0};
            
            if (r13)
            {
                rcx_3 = arg2[4];
                char rdi_2 = *rcx_3;
                
                if (!arg_20)
                {
                    if (rdi_2 >= 0x30)
                    {
                        while (true)
                        {
                            r12 = 0;
                            zmm6 = {0};
                            
                            if (rdi_2 > 0x39)
                                goto label_140002383;
                            
                            if (r14 >= 0x1999999999999999)
                            {
                                if (r14 != 0x1999999999999999)
                                    break;
                                
                                if (rdi_2 > 0x35)
                                    break;
                            }
                            
                            sub_14000c9d0(arg2);
                            rsi += 1;
                            r14 = rdi_2 - 0x30 + r14 * 0xa;
                            rcx_3 = arg2[4];
                            rdi_2 = *rcx_3;
                            
                            if (rdi_2 < 0x30)
                            {
                                zmm6 = {0};
                                goto label_140002383;
                            }
                        }
                        
                    label_14000231b:
                        r12 = 1;
                        
                        if (r14 < 0)
                        {
                            zmm6 = r14 >> 1 | (r14 & 1);
                            zmm6 = zmm6 + zmm6;
                        }
                        else
                            zmm6 = r14;
                        
                        if (*rcx_3 >= 0x30)
                        {
                            char i = *rcx_3;
                            
                            while (i <= 0x39)
                            {
                                sub_14000c9d0(arg2);
                                rcx_3 = arg2[4];
                                int32_t rax_11 = i - 0x30;
                                zmm6 = zmm6 * zmm8;
                                i = *rcx_3;
                                zmm6 = zmm6 + _mm_cvtepi32_pd(rax_11);
                                
                                if (i < 0x30)
                                    break;
                            }
                        }
                    }
                }
                else if (rdi_2 >= 0x30)
                {
                    while (true)
                    {
                        r12 = 0;
                        zmm6 = {0};
                        
                        if (rdi_2 > 0x39)
                            goto label_140002383;
                        
                        if (r14 >= 0xccccccccccccccc)
                        {
                            if (r14 != 0xccccccccccccccc)
                                break;
                            
                            if (rdi_2 > 0x38)
                                break;
                        }
                        
                        sub_14000c9d0(arg2);
                        rsi += 1;
                        r14 = rdi_2 - 0x30 + r14 * 0xa;
                        rcx_3 = arg2[4];
                        rdi_2 = *rcx_3;
                        
                        if (rdi_2 < 0x30)
                        {
                            zmm6 = {0};
                            goto label_140002383;
                        }
                    }
                    
                    goto label_14000231b;
                }
            }
            
            goto label_140002383;
        }
        
        if (*(rbp + 0x30))
            result = _wassert(u"!HasParseError()", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                0x60c);
        
        rcx_32 = arg2[4] - arg2[1] + arg2[6];
        *(rbp + 0x30) = 3;
        *(rbp + 0x38) = rcx_32;
    }
    else
    {
        r15_1 = 0;
        sub_14000c9d0(arg2);
        rcx_3 = arg2[4];
        r12 = 0;
        zmm7 = {0};
        zmm6 = {0};
    label_140002383:
        int32_t r13_1 = 0;
        
        if (*rcx_3 != 0x2e)
        {
        label_140002448:
            int64_t rsi_3 = rcx - rax_1 + rax;
            int64_t var_98_1 = rsi_3;
            char rcx_26 = *arg2[4];
            uint64_t rdi_4;
            
            if (rcx_26 != 0x65)
                rdi_4 = 0;
            
            if (rcx_26 != 0x65 && rcx_26 != 0x45)
                goto label_140002645;
            
            sub_14000c9d0(arg2);
            
            if (!r12)
            {
                uint64_t rcx_28 = r14;
                
                if (arg_10 == r12)
                    rcx_28 = r15_1;
                
                if (rcx_28 < 0)
                {
                    zmm6 = rcx_28 >> 1 | (rcx_28 & 1);
                    zmm6 = zmm6 + zmm6;
                }
                else
                    zmm6 = rcx_28;
                
                r12 = 1;
            }
            
            rsi_3 = 0;
            uint32_t rdi_5 = *arg2[4];
            
            if (rdi_5 == 0x2b)
            {
                sub_14000c9d0(arg2);
                rdi_5 = *arg2[4];
            }
            else if (rdi_5 == 0x2d)
            {
                sub_14000c9d0(arg2);
                rsi_3 = 1;
                rdi_5 = *arg2[4];
            }
            
            result = rdi_5 - 0x30;
            
            if (result > 9)
            {
                if (*(rbp + 0x30))
                    result = _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x68c);
                
                rcx_32 = arg2[4] - arg2[1] + arg2[6];
                *(rbp + 0x30) = 0xf;
                *(rbp + 0x38) = rcx_32;
            }
            else
            {
                sub_14000c9d0(arg2);
                rdi_4 = rdi_5 - 0x30;
                
                if (rsi_3)
                {
                    if (r13_1 > 0)
                        _wassert(u"expFrac <= 0", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x677);
                    
                    char i_1 = *arg2[4];
                    
                    if (i_1 >= 0x30)
                    {
                        while (i_1 <= 0x39)
                        {
                            sub_14000c9d0(arg2);
                            rdi_4 = i_1 + ((rdi_4 * 5 - 0x18) << 1);
                            
                            if (rdi_4 > (r13_1 + 0x7ffffff7) / 0xa)
                            {
                                char j = *arg2[4];
                                
                                if (j >= 0x30)
                                {
                                    while (j <= 0x39)
                                    {
                                        sub_14000c9d0(arg2);
                                        j = *arg2[4];
                                        
                                        if (j < 0x30)
                                            break;
                                    }
                                }
                            }
                            
                            i_1 = *arg2[4];
                            
                            if (i_1 < 0x30)
                                break;
                        }
                    }
                    
                    rdi_4 = -(rdi_4);
                    goto label_140002638;
                }
                
                char result_1 = *arg2[4];
                
                if (result_1 < 0x30)
                {
                label_140002638:
                    rsi_3 = var_98_1;
                    rbp = arg1;
                label_140002645:
                    
                    if (!r12)
                    {
                        if (!arg_10)
                        {
                            if (!arg_20)
                                result = sub_14000da20(arg3, r15_1);
                            else
                                result = sub_14000a030(arg3, -(r15_1));
                        }
                        else if (!arg_20)
                            result = sub_14000d9b0(arg3, r14);
                        else
                            result = sub_140009fb0(arg3, -(r14));
                        
                        if (!result)
                        {
                            if (*(rbp + 0x30))
                                result = _wassert(u"!HasParseError()", 
                                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                "apidjson\reader.h", 
                                    0x6d3);
                            
                            *(rbp + 0x30) = 0x10;
                            *(rbp + 0x38) = rsi_3;
                        }
                    }
                    else
                    {
                        int32_t rax_31 = rdi_4 + r13_1;
                        
                        if (rax_31 < 0xfffffecc)
                            zmm6 = zmm6 / 1e+308;
                        
                        int32_t rdx_4 = rax_31 + 0x134;
                        
                        if (rax_31 >= 0xfffffecc)
                            rdx_4 = rax_31;
                        
                        uint128_t zmm0_1;
                        zmm0_1 = sub_140008930(zmm6, rdx_4);
                        zmm6 = zmm0_1;
                        
                        if (zmm0_1 <= 1.7976931348623157e+308)
                        {
                            if (arg_20)
                                zmm6 ^= data_14001a400;
                            
                            result = sub_140004550(arg3 + 0x20, 1);
                            *result = {0};
                            *(result + 0xe) = 0x216;
                            *result = zmm6;
                        }
                        else
                        {
                            if (*(rbp + 0x30))
                                result = _wassert(u"!HasParseError()", 
                                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                "apidjson\reader.h", 
                                    0x6bb);
                            
                            *(rbp + 0x30) = 0xd;
                            *(rbp + 0x38) = rsi_3;
                        }
                    }
                }
                else
                {
                    while (true)
                    {
                        if (result_1 > 0x39)
                            goto label_140002638;
                        
                        sub_14000c9d0(arg2);
                        result = result_1;
                        rdi_4 = result + ((rdi_4 * 5 - 0x18) << 1);
                        
                        if (rdi_4 > 0x134 - r13_1)
                        {
                            if (*(arg1 + 0x30))
                                result = _wassert(u"!HasParseError()", 
                                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                "apidjson\reader.h", 
                                    0x687);
                            
                            *(arg1 + 0x38) = var_98_1;
                            *(arg1 + 0x30) = 0xd;
                            break;
                        }
                        
                        result_1 = *arg2[4];
                        
                        if (result_1 < 0x30)
                            goto label_140002638;
                    }
                }
            }
        }
        else
        {
            sub_14000c9d0(arg2);
            char* rcx_19 = arg2[4];
            uint32_t rdi_3 = *rcx_19;
            result = rdi_3 - 0x30;
            
            if (result <= 9)
            {
                char* rdx_2;
                
                if (r12)
                {
                    rdx_2 = rcx_19;
                label_1400024a3:
                    char i_2 = *rdx_2;
                    
                    while (i_2 <= 0x39)
                    {
                        sub_14000c9d0(arg2);
                        
                        if (rsi < 0x11)
                        {
                            zmm6 = zmm6 * zmm8;
                            r13_1 -= 1;
                            uint128_t zmm0;
                            zmm0 = _mm_cvtepi32_pd(i_2 - 0x30) + zmm6;
                            zmm6 = zmm0;
                            
                            if (!(zmm0 <= zmm7))
                                rsi += 1;
                        }
                        
                        i_2 = *arg2[4];
                        
                        if (i_2 < 0x30)
                            break;
                    }
                }
                else
                {
                    if (!arg_10)
                        r14 = r15_1;
                    
                    do
                    {
                        rdx_2 = rcx_19;
                        
                        if (rdi_3 > 0x39)
                            break;
                        
                        if (r14 > 0x1fffffffffffff)
                            break;
                        
                        sub_14000c9d0(arg2);
                        r13_1 -= 1;
                        r14 = rdi_3 - 0x30 + r14 * 0xa;
                        
                        if (r14)
                            rsi += 1;
                        
                        rcx_19 = arg2[4];
                        rdx_2 = rcx_19;
                        rdi_3 = *rcx_19;
                    } while (rdi_3 >= 0x30);
                    
                    if (r14 < 0)
                    {
                        zmm6 = r14 >> 1 | (r14 & 1);
                        zmm6 = zmm6 + zmm6;
                    }
                    else
                        zmm6 = r14;
                    
                    r12 = 1;
                    
                    if (*rdx_2 >= 0x30)
                        goto label_1400024a3;
                }
                goto label_140002448;
            }
            
            if (*(rbp + 0x30))
                result = _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x637);
            
            rcx_32 = arg2[4] - arg2[1] + arg2[6];
            *(rbp + 0x30) = 0xe;
            *(rbp + 0x38) = rcx_32;
        }
    }
    return result;
}

int128_t* sub_1400028a0(void* arg1, int64_t* arg2, void* arg3)
{
    if (**arg2 != 0x7b)
        _wassert(u"is.Peek() == '{'", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
            0x2e5);
    
    *arg2 += 1;
    int64_t* r14 = arg3 + 0x20;
    int128_t* rax_1 = sub_140004550(r14, 1);
    *rax_1 = {0};
    *(rax_1 + 0xe) = 3;
    char* rbx = *arg2;
    int128_t* rdx = arg2[1];
    int128_t* rax_2;
    
    while (true)
    {
        rax_2 = *rbx;
        
        if (rax_2 > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rax_2))
            break;
        
        rbx = &rbx[1];
    }
    
    *arg2 = rbx;
    arg2[1] = rdx;
    
    if (!*(arg1 + 0x30))
    {
        if (*rbx != 0x7d)
        {
            int32_t r12_1 = 0;
            
            while (true)
            {
                if (*rbx != 0x22)
                {
                    rax_2 = *arg2 - arg2[1];
                    *(arg1 + 0x30) = 4;
                    goto label_140002c27;
                }
                
                char* var_68 = rbx;
                void** var_58_1 = arg2;
                var_68 = &rbx[1];
                void* var_88 = arg1;
                int32_t var_80_1 = 0;
                sub_1400034d0(arg1, &var_68, &var_88);
                
                if (!*(arg1 + 0x30))
                {
                    uint64_t rsi_1 = var_80_1;
                    int32_t rbp_1 = rsi_1 - 1;
                    void* rbx_3 = var_88;
                    
                    if (*(rbx_3 + 0x18) - *(rbx_3 + 0x10) < rsi_1)
                        _wassert(u"GetSize() >= count * sizeof(T)", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                        "nternal/stack.h", 
                            0x8b);
                    
                    *(rbx_3 + 0x18) -= rsi_1;
                    void* rbx_4 = *(rbx_3 + 0x18);
                    int128_t* rax_6 = sub_140004550(r14, 1);
                    
                    if (!*(arg3 + 0x10))
                        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
                    
                    int64_t* r14_1 = *(arg3 + 0x10);
                    *rax_6 = {0};
                    void* const rax_7 = &data_140018ea0;
                    
                    if (rbx_4)
                        rax_7 = rbx_4;
                    
                    void* const var_78 = rax_7;
                    int32_t var_70_1 = rbp_1;
                    
                    if (!rbx_4 && rbp_1)
                        _wassert(u"str != 0 || len == 0u", 
                            u".\rapidjson\include\rapidjson/document.h", 0x19c);
                    
                    sub_14000d8d0(rax_6, &var_78, r14_1);
                    r14 = arg3 + 0x20;
                }
                
                *var_58_1 = var_68;
                var_58_1[1] = rdx;
                
                if (*(arg1 + 0x30))
                    return rdx;
                
                char* rdx_3 = *arg2;
                rax_2 = arg2[1];
                
                while (true)
                {
                    int64_t rcx_6 = *rdx_3;
                    
                    if (rcx_6 > 0x20)
                        break;
                    
                    if (!TEST_BITQ(0x100002600, rcx_6))
                        break;
                    
                    rdx_3 = &rdx_3[1];
                }
                
                *arg2 = rdx_3;
                arg2[1] = rax_2;
                
                if (*(arg1 + 0x30))
                    return rax_2;
                
                if (*rdx_3 != 0x3a)
                {
                    rax_2 = rdx_3 - arg2[1];
                    *(arg1 + 0x30) = 5;
                    goto label_140002c27;
                }
                
                char* rdx_4 = &rdx_3[1];
                *arg2 = rdx_4;
                
                while (true)
                {
                    rax_2 = *rdx_4;
                    
                    if (rax_2 > 0x20)
                        break;
                    
                    if (!TEST_BITQ(0x100002600, rax_2))
                        break;
                    
                    rdx_4 = &rdx_4[1];
                }
                
                *arg2 = rdx_4;
                
                if (*(arg1 + 0x30))
                    return rax_2;
                
                rax_2 = sub_140003c40(arg1, arg2, arg3);
                
                if (*(arg1 + 0x30))
                    return rax_2;
                
                char* rcx_8 = *arg2;
                rdx = arg2[1];
                
                while (true)
                {
                    rax_2 = *rcx_8;
                    
                    if (rax_2 > 0x20)
                        break;
                    
                    if (!TEST_BITQ(0x100002600, rax_2))
                        break;
                    
                    rcx_8 = &rcx_8[1];
                }
                
                *arg2 = rcx_8;
                arg2[1] = rdx;
                
                if (*(arg1 + 0x30))
                    return rax_2;
                
                r12_1 += 1;
                rax_2 = *rcx_8;
                
                if (rax_2 != 0x2c)
                {
                    if (rax_2 != 0x7d)
                    {
                        *(arg1 + 0x30) = 6;
                        *(arg1 + 0x38) = rcx_8 - rdx;
                        return rax_2;
                    }
                    
                    *arg2 = &rcx_8[1];
                    rax_2 = sub_1400080b0(arg3, r12_1);
                    
                    if (rax_2)
                        return rax_2;
                    
                    if (!*(arg1 + 0x30))
                        break;
                    
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x315);
                    rax_2 = *arg2 - arg2[1];
                    *(arg1 + 0x30) = 0x10;
                    goto label_140002c27;
                }
                
                rbx = &rcx_8[1];
                *arg2 = rbx;
                
                while (true)
                {
                    rax_2 = *rbx;
                    
                    if (rax_2 > 0x20)
                        break;
                    
                    if (!TEST_BITQ(0x100002600, rax_2))
                        break;
                    
                    rbx = &rbx[1];
                }
                
                *arg2 = rbx;
                
                if (*(arg1 + 0x30))
                    return rax_2;
            }
            
        label_140002976:
            rax_2 = *arg2 - arg2[1];
            *(arg1 + 0x30) = 0x10;
        label_140002c27:
            *(arg1 + 0x38) = rax_2;
        }
        else
        {
            *arg2 = &rbx[1];
            rax_2 = sub_1400080b0(arg3, 0);
            
            if (!rax_2)
            {
                if (*(arg1 + 0x30))
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x2f0);
                
                goto label_140002976;
            }
        }
    }
    
    return rax_2;
}

int128_t* sub_140002c40(void* arg1, int64_t* arg2, void* arg3)
{
    if (*arg2[4] != 0x7b)
        _wassert(u"is.Peek() == '{'", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
            0x2e5);
    
    sub_14000c9d0(arg2);
    int64_t* r14 = arg3 + 0x20;
    int128_t* result = sub_140004550(r14, 1);
    *result = {0};
    *(result + 0xe) = 3;
    char* rcx_5;
    int64_t rdx;
    
    while (true)
    {
        rcx_5 = arg2[4];
        rdx = *rcx_5;
        
        if (rdx > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rdx))
            break;
        
        result = sub_14000c9d0(arg2);
    }
    
    if (!*(arg1 + 0x30))
    {
        if (rdx != 0x7d)
        {
            int32_t r12_1 = 0;
            
            while (true)
            {
                void* rcx_20;
                
                if (*rcx_5 != 0x22)
                {
                    rcx_20 = arg2[6] - arg2[1] + arg2[4];
                    *(arg1 + 0x30) = 4;
                }
                else
                {
                    sub_14000c9d0(arg2);
                    void* var_48 = arg1;
                    int32_t var_40_1 = 0;
                    result = sub_140003880(arg1, arg2, &var_48);
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    void* rdi_1 = var_48;
                    uint64_t rsi_1 = var_40_1;
                    int32_t rbp_1 = rsi_1 - 1;
                    
                    if (*(rdi_1 + 0x18) - *(rdi_1 + 0x10) < rsi_1)
                        _wassert(u"GetSize() >= count * sizeof(T)", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                        "nternal/stack.h", 
                            0x8b);
                    
                    *(rdi_1 + 0x18) -= rsi_1;
                    void* rdi_2 = *(rdi_1 + 0x18);
                    int128_t* rax_3 = sub_140004550(r14, 1);
                    
                    if (!*(arg3 + 0x10))
                        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
                    
                    int64_t* r14_1 = *(arg3 + 0x10);
                    void* const rax_4 = &data_140018ea0;
                    int32_t var_30_1 = rbp_1;
                    
                    if (rdi_2)
                        rax_4 = rdi_2;
                    
                    void* const var_38 = rax_4;
                    *rax_3 = {0};
                    
                    if (!rdi_2 && rbp_1)
                        _wassert(u"str != 0 || len == 0u", 
                            u".\rapidjson\include\rapidjson/document.h", 0x19c);
                    
                    result = sub_14000d8d0(rax_3, &var_38, r14_1);
                    r14 = arg3 + 0x20;
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    int64_t rcx_10;
                    
                    while (true)
                    {
                        result = arg2[4];
                        rcx_10 = *result;
                        
                        if (rcx_10 > 0x20)
                            break;
                        
                        if (!TEST_BITQ(0x100002600, rcx_10))
                            break;
                        
                        sub_14000c9d0(arg2);
                    }
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    if (rcx_10 != 0x3a)
                    {
                        rcx_20 = arg2[6] - arg2[1] + result;
                        *(arg1 + 0x30) = 5;
                    }
                    else
                    {
                        int64_t rcx_13;
                        
                        do
                        {
                            sub_14000c9d0(arg2);
                            result = arg2[4];
                            rcx_13 = *result;
                            
                            if (rcx_13 > 0x20)
                                break;
                        } while (TEST_BITQ(0x100002600, rcx_13));
                        
                        if (*(arg1 + 0x30))
                            break;
                        
                        result = sub_140004090(arg1, arg2, arg3);
                        
                        if (*(arg1 + 0x30))
                            break;
                        
                        int64_t rcx_15;
                        char* rdx_7;
                        
                        while (true)
                        {
                            rdx_7 = arg2[4];
                            rcx_15 = *rdx_7;
                            
                            if (rcx_15 > 0x20)
                                break;
                            
                            if (!TEST_BITQ(0x100002600, rcx_15))
                                break;
                            
                            result = sub_14000c9d0(arg2);
                        }
                        
                        if (*(arg1 + 0x30))
                            break;
                        
                        r12_1 += 1;
                        
                        if (rcx_15 != 0x2c)
                        {
                            if (rcx_15 == 0x7d)
                            {
                                sub_14000c9d0(arg2);
                                result = sub_1400080b0(arg3, r12_1);
                                
                                if (!result)
                                {
                                    if (*(arg1 + 0x30))
                                        result = _wassert(u"!HasParseError()", 
                                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\i"
                                        "nclude\rapidjson\reader.h", 
                                            0x315);
                                    
                                    *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                                    *(arg1 + 0x30) = 0x10;
                                }
                                
                                break;
                            }
                            
                            rcx_20 = arg2[6] - arg2[1] + rdx_7;
                            *(arg1 + 0x30) = 6;
                        }
                        else
                        {
                            do
                            {
                                sub_14000c9d0(arg2);
                                rcx_5 = arg2[4];
                                result = *rcx_5;
                                
                                if (result > 0x20)
                                    break;
                            } while (TEST_BITQ(0x100002600, result));
                            
                            if (*(arg1 + 0x30))
                                break;
                            
                            continue;
                        }
                    }
                }
                
                *(arg1 + 0x38) = rcx_20;
                break;
            }
        }
        else
        {
            sub_14000c9d0(arg2);
            result = sub_1400080b0(arg3, 0);
            
            if (!result)
            {
                if (*(arg1 + 0x30))
                    result = _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x2f0);
                
                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                *(arg1 + 0x30) = 0x10;
            }
        }
    }
    
    return result;
}

int128_t* sub_140002ff0(int128_t* arg1, int64_t* arg2)
{
    int64_t var_68 = arg1[2];
    int64_t var_60 = 0;
    int64_t var_58 = {0};
    int128_t var_48 = data_14001a3f0;
    int32_t var_28 = 2;
    int128_t* arg_8 = arg1;
    int32_t var_38 = 0;
    int64_t var_30 = 0;
    int64_t* arg_10 = &var_68;
    char* rdx = *arg2;
    int64_t rax_1 = arg2[1];
    int64_t rcx;
    
    while (true)
    {
        rcx = *rdx;
        
        if (rcx > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rcx))
            break;
        
        rdx = &rdx[1];
    }
    
    *arg2 = rdx;
    arg2[1] = rax_1;
    rcx = var_38;
    int32_t var_78;
    int32_t var_74_2;
    int64_t var_70_2;
    int32_t var_34;
    
    if (var_38)
    {
        var_78 = var_38;
        var_74_2 = var_34;
        var_70_2 = var_30;
    }
    else if (*rdx)
    {
        sub_140003c40(&var_68, arg2, arg1);
        
        if (!var_38)
        {
            char* rdx_2 = *arg2;
            int64_t rax_5 = arg2[1];
            int64_t rcx_4;
            
            while (true)
            {
                rcx_4 = *rdx_2;
                
                if (rcx_4 > 0x20)
                    break;
                
                if (!TEST_BITQ(0x100002600, rcx_4))
                    break;
                
                rdx_2 = &rdx_2[1];
            }
            
            *arg2 = rdx_2;
            arg2[1] = rax_5;
            rcx_4 = var_38;
            
            if (var_38)
            {
                var_78 = var_38;
                var_74_2 = var_34;
                var_70_2 = var_30;
            }
            else if (!*rdx_2)
            {
                var_78 = 0;
                var_74_2 = var_34;
                var_70_2 = var_30;
            }
            else
            {
                if (rcx_4)
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x247);
                
                int32_t var_38_2 = 2;
                int64_t rcx_6 = *arg2 - arg2[1];
                int64_t var_30_2 = rcx_6;
                var_78 = 2;
                int32_t var_74_1 = var_34;
                int64_t var_70_1 = rcx_6;
            }
        }
        else
        {
            var_78 = var_38;
            var_74_2 = var_34;
            var_70_2 = var_30;
        }
    }
    else
    {
        if (rcx)
            _wassert(u"!HasParseError()", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                0x23b);
        
        int32_t var_38_1 = 1;
        int64_t rcx_2 = *arg2 - arg2[1];
        int64_t var_30_1 = rcx_2;
        var_78 = 1;
        int32_t var_74 = var_34;
        int64_t var_70 = rcx_2;
    }
    *(&var_58 + 8) = var_58;
    arg1[5] = var_78;
    
    if (!arg1[5])
    {
        if (*(arg1 + 0x38) - arg1[3] != 0x10)
            _wassert(u"stack_.GetSize() == sizeof(ValueType)", 
                u".\rapidjson\include\rapidjson/document.h", 0xa59);
        
        if (*(arg1 + 0x38) - arg1[3] < 0x10)
            _wassert(u"GetSize() >= count * sizeof(T)", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
                0x8b);
        
        *(arg1 + 0x38) -= 0x10;
        int128_t* rcx_7 = *(arg1 + 0x38);
        
        if (arg1 != rcx_7)
        {
            int128_t zmm0 = *rcx_7;
            *(rcx_7 + 0xe) = 0;
            *arg1 = zmm0;
        }
    }
    
    int64_t rcx_8 = arg1[3];
    *(arg1 + 0x38) = rcx_8;
    free(rcx_8);
    __builtin_memset(&arg1[3], 0, 0x18);
    free(var_58);
    sub_140014cdc(var_60);
    return arg1;
}

int128_t* sub_140003260(int128_t* arg1, int64_t* arg2)
{
    int64_t* rbx = arg2;
    int64_t var_68 = arg1[2];
    int64_t var_60 = 0;
    int64_t var_58 = {0};
    int128_t var_48 = data_14001a3f0;
    int32_t var_28 = 2;
    int128_t* arg_8 = arg1;
    int32_t var_38 = 0;
    int64_t var_30 = 0;
    int64_t* arg_10 = &var_68;
    int64_t rcx;
    
    while (true)
    {
        rcx = *rbx[4];
        
        if (rcx > 0x20)
            break;
        
        if (!TEST_BITQ(0x100002600, rcx))
            break;
        
        sub_14000c9d0(rbx);
    }
    
    arg2 = var_38;
    int32_t var_78;
    int32_t var_74_2;
    int64_t var_70_2;
    int32_t var_34;
    
    if (var_38)
    {
        var_78 = var_38;
        var_74_2 = var_34;
        var_70_2 = var_30;
    }
    else if (rcx)
    {
        sub_140004090(&var_68, rbx, arg1);
        
        if (!var_38)
        {
            int64_t rcx_6;
            
            while (true)
            {
                rcx_6 = *rbx[4];
                
                if (rcx_6 > 0x20)
                    break;
                
                if (!TEST_BITQ(0x100002600, rcx_6))
                    break;
                
                sub_14000c9d0(rbx);
            }
            
            if (var_38)
            {
                var_78 = var_38;
                var_74_2 = var_34;
                var_70_2 = var_30;
            }
            else if (!rcx_6)
            {
                var_78 = 0;
                var_74_2 = var_34;
                var_70_2 = var_30;
            }
            else
            {
                if (var_38)
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x247);
                
                int32_t var_38_2 = 2;
                int64_t rcx_10 = rbx[6] - rbx[1] + rbx[4];
                int64_t var_30_2 = rcx_10;
                var_78 = 2;
                int32_t var_74_1 = var_34;
                int64_t var_70_1 = rcx_10;
            }
        }
        else
        {
            var_78 = var_38;
            var_74_2 = var_34;
            var_70_2 = var_30;
        }
    }
    else
    {
        if (arg2)
            _wassert(u"!HasParseError()", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                0x23b);
        
        int32_t var_38_1 = 1;
        int64_t rcx_4 = rbx[6] - rbx[1] + rbx[4];
        int64_t var_30_1 = rcx_4;
        var_78 = 1;
        int32_t var_74 = var_34;
        int64_t var_70 = rcx_4;
    }
    *(&var_58 + 8) = var_58;
    arg1[5] = var_78;
    
    if (!arg1[5])
    {
        if (*(arg1 + 0x38) - arg1[3] != 0x10)
            _wassert(u"stack_.GetSize() == sizeof(ValueType)", 
                u".\rapidjson\include\rapidjson/document.h", 0xa59);
        
        if (*(arg1 + 0x38) - arg1[3] < 0x10)
            _wassert(u"GetSize() >= count * sizeof(T)", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
                0x8b);
        
        *(arg1 + 0x38) -= 0x10;
        int128_t* rcx_11 = *(arg1 + 0x38);
        
        if (arg1 != rcx_11)
        {
            int128_t zmm0 = *rcx_11;
            *(rcx_11 + 0xe) = 0;
            *arg1 = zmm0;
        }
    }
    
    int64_t rcx_12 = arg1[3];
    *(arg1 + 0x38) = rcx_12;
    free(rcx_12);
    __builtin_memset(&arg1[3], 0, 0x18);
    free(var_58);
    sub_140014cdc(var_60);
    return arg1;
}

char* sub_1400034d0(void* arg1, int64_t* arg2, int64_t* arg3)
{
    char* result;
    
    while (true)
    {
        char* rcx = *arg2;
        char rdx = *rcx;
        
        if (rdx != 0x5c)
        {
            if (rdx == 0x22)
            {
                *arg2 = &rcx[1];
                return sub_14000c8a0(arg3, 0);
            }
            
            if (rdx < 0x20)
            {
                int32_t rax_16 = *(arg1 + 0x30);
                
                if (rdx)
                {
                    if (rax_16)
                        _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x422);
                    
                    result = *arg2 - arg2[1];
                    *(arg1 + 0x38) = result;
                    *(arg1 + 0x30) = 0xc;
                }
                else
                {
                    if (rax_16)
                        _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x420);
                    
                    result = *arg2 - arg2[1];
                    *(arg1 + 0x38) = result;
                    *(arg1 + 0x30) = 0xb;
                }
                
                break;
            }
            
            *arg2 = &rcx[1];
            sub_14000c8a0(arg3, rdx);
        }
        else
        {
            result = &rcx[1];
            *arg2 = result;
            uint64_t rdx_1 = *result;
            
            if (!*(rdx_1 + &data_14001a2d0))
            {
                void* rbx_3 = rcx - arg2[1];
                
                if (rdx_1 != 0x75)
                {
                    if (*(arg1 + 0x30))
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x417);
                    
                    *(arg1 + 0x30) = 0xa;
                    *(arg1 + 0x38) = rbx_3;
                    break;
                }
                
                *arg2 = &rcx[2];
                result = sub_1400018a0(arg1, arg2, rbx_3);
                int32_t rdx_6 = result;
                
                if (*(arg1 + 0x30))
                    break;
                
                int32_t r10_1 = &result[-0xd800];
                
                if (r10_1 <= 0x7ff)
                {
                    if (result > 0xdbff)
                        goto label_140003793;
                    
                    char* r8_2 = *arg2;
                    
                    if (*r8_2 == 0x5c)
                        *arg2 = &r8_2[1];
                    
                    if (*r8_2 != 0x5c || r8_2[1] != 0x75)
                    {
                        if (!*(arg1 + 0x30))
                            goto label_140003793;
                        
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x407);
                    label_140003793:
                        *(arg1 + 0x30) = 9;
                        *(arg1 + 0x38) = rbx_3;
                        break;
                    }
                    
                    char* r8_4 = &r8_2[2];
                    result = nullptr;
                    *arg2 = r8_4;
                    
                    for (int32_t i = 0; i < 4; )
                    {
                        int32_t rdx_7 = *r8_4;
                        result = (result << 4) + rdx_7;
                        
                        if (rdx_7 - 0x30 <= 9)
                            result = result - 0x30;
                        else if (rdx_7 - 0x41 > 5)
                        {
                            rdx_7 -= 0x61;
                            
                            if (rdx_7 > 5)
                            {
                                if (*(arg1 + 0x30))
                                    result = _wassert(u"!HasParseError()", 
                                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\r"
                                    "apidjson\reader.h", 
                                        0x397);
                                
                                *(arg1 + 0x30) = 8;
                                *(arg1 + 0x38) = rbx_3;
                                goto label_140003871;
                            }
                            
                            result = result - 0x57;
                        }
                        else
                            result = result - 0x37;
                        
                        r8_4 = &r8_4[1];
                        i += 1;
                        *arg2 = r8_4;
                    }
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    if (&result[-0xdc00] > 0x3ff)
                        goto label_140003793;
                    
                    rdx_6 = (r10_1 << 0xa | (result - 0xdc00)) + 0x10000;
                }
                
                sub_1400013f0(arg3, rdx_6);
            }
            else
            {
                *arg2 = &rcx[2];
                int64_t* rbx_1 = *arg3;
                char r15_1 = *(rdx_1 + &data_14001a2d0);
                int64_t rdx_2 = rbx_1[4];
                int64_t rdi_1 = rbx_1[3];
                
                if (rdx_2 - rdi_1 < 1)
                {
                    int64_t rcx_1 = rbx_1[2];
                    uint64_t _Size_1;
                    
                    if (rcx_1)
                    {
                        int64_t rdx_3 = rdx_2 - rcx_1;
                        _Size_1 = ((rdx_3 + 1) >> 1) + rdx_3;
                    }
                    else if (*rbx_1 != rcx_1)
                    {
                        _Size_1 = rbx_1[5];
                        rcx_1 = 0;
                    }
                    else
                    {
                        int64_t rax_4 = operator new(1);
                        rcx_1 = rbx_1[2];
                        rdi_1 = rbx_1[3];
                        *rbx_1 = rax_4;
                        rbx_1[1] = rax_4;
                        _Size_1 = rbx_1[5];
                    }
                    
                    int64_t rdi_2 = rdi_1 - rcx_1;
                    uint64_t _Size = rdi_2 + 1;
                    
                    if (_Size_1 >= _Size)
                        _Size = _Size_1;
                    
                    int64_t rax_7;
                    
                    if (_Size)
                        rax_7 = realloc(rcx_1, _Size);
                    else
                    {
                        free(rcx_1);
                        rax_7 = 0;
                    }
                    
                    rdi_1 = rdi_2 + rax_7;
                    rbx_1[2] = rax_7;
                    rbx_1[3] = rdi_1;
                    rbx_1[4] = rax_7 + _Size;
                }
                
                if (!rdi_1)
                    _wassert(u"stackTop_", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                    "nternal/stack.h", 
                        0x82);
                
                if (rbx_1[4] - rbx_1[3] < 1)
                    _wassert(
                        u"static_cast<std::ptrdiff_t>(sizeof(T) * count) <= (stackEnd_ - stackTop_)", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                    "nternal/stack.h", 0x83);
                
                char* rcx_2 = rbx_1[3];
                rbx_1[3] = &rcx_2[1];
                *rcx_2 = r15_1;
                arg3[1] += 1;
            }
        }
    }
    
label_140003871:
    return result;
}

char* sub_140003880(void* arg1, int64_t* arg2, int64_t* arg3)
{
    char* result;
    
    while (true)
    {
        char* rsi_1 = arg2[4];
        char rbx_1 = *rsi_1;
        
        if (rbx_1 != 0x5c)
        {
            if (rbx_1 == 0x22)
            {
                sub_14000c9d0(arg2);
                return sub_14000c8a0(arg3, 0);
            }
            
            if (rbx_1 < 0x20)
            {
                result = *(arg1 + 0x30);
                
                if (rbx_1)
                {
                    if (result)
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x422);
                    
                    *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                    *(arg1 + 0x30) = 0xc;
                }
                else
                {
                    if (result)
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x420);
                    
                    *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                    *(arg1 + 0x30) = 0xb;
                }
                
                break;
            }
            
            sub_14000c9d0(arg2);
            sub_14000c8a0(arg3, rbx_1);
        }
        else
        {
            int64_t rbx_2 = arg2[6];
            int64_t rbp_1 = arg2[1];
            sub_14000c9d0(arg2);
            result = arg2[4];
            uint64_t r14_1 = *result;
            
            if (!*(r14_1 + &data_14001a030))
            {
                void* r12_1 = rbx_2 - rbp_1 + rsi_1;
                
                if (r14_1 != 0x75)
                {
                    if (*(arg1 + 0x30))
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x417);
                    
                    *(arg1 + 0x30) = 0xa;
                    *(arg1 + 0x38) = r12_1;
                    break;
                }
                
                sub_14000c9d0(arg2);
                result = sub_140001950(arg1, arg2, r12_1);
                
                if (*(arg1 + 0x30))
                    break;
                
                int32_t rbp_2 = &result[-0xd800];
                
                if (rbp_2 <= 0x7ff)
                {
                    if (result > 0xdbff)
                        goto label_140003b4d;
                    
                    result = arg2[4];
                    
                    if (*result != 0x5c)
                    {
                    label_140003b2c:
                        
                        if (!*(arg1 + 0x30))
                            goto label_140003b4d;
                        
                        result = _wassert(u"!HasParseError()", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\r"
                        "eader.h", 
                            0x407);
                    label_140003b4d:
                        *(arg1 + 0x30) = 9;
                        *(arg1 + 0x38) = r12_1;
                        break;
                    }
                    
                    sub_14000c9d0(arg2);
                    result = arg2[4];
                    
                    if (*result != r14_1)
                        goto label_140003b2c;
                    
                    sub_14000c9d0(arg2);
                    int32_t rbx_5 = 0;
                    
                    for (int32_t i = 0; i < 4; i += 1)
                    {
                        int32_t rcx_8 = *arg2[4];
                        int32_t rbx_7 = (rbx_5 << 4) + rcx_8;
                        
                        if (rcx_8 - 0x30 > 9)
                        {
                            result = rcx_8 - 0x41;
                            
                            if (result > 5)
                            {
                                rcx_8 -= 0x61;
                                
                                if (rcx_8 > 5)
                                {
                                    if (*(arg1 + 0x30))
                                        result = _wassert(u"!HasParseError()", 
                                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\i"
                                        "nclude\rapidjson\reader.h", 
                                            0x397);
                                    
                                    *(arg1 + 0x30) = 8;
                                    rbx_5 = 0;
                                    *(arg1 + 0x38) = r12_1;
                                    break;
                                }
                                
                                rbx_5 = rbx_7 - 0x57;
                            }
                            else
                                rbx_5 = rbx_7 - 0x37;
                        }
                        else
                            rbx_5 = rbx_7 - 0x30;
                        
                        result = sub_14000c9d0(arg2);
                    }
                    
                    if (*(arg1 + 0x30))
                        break;
                    
                    result = rbx_5 - 0xdc00;
                    
                    if (result > 0x3ff)
                        goto label_140003b4d;
                    
                    result = ((rbx_5 - 0xdc00) | rbp_2 << 0xa) + 0x10000;
                }
                
                sub_1400013f0(arg3, result);
            }
            else
            {
                sub_14000c9d0(arg2);
                int64_t* rbx_3 = *arg3;
                char r14_2 = *(r14_1 + &data_14001a030);
                int64_t rdx = rbx_3[4];
                int64_t rsi_2 = rbx_3[3];
                
                if (rdx - rsi_2 < 1)
                {
                    int64_t rcx_2 = rbx_3[2];
                    uint64_t _Size_1;
                    
                    if (rcx_2)
                    {
                        int64_t rdx_1 = rdx - rcx_2;
                        _Size_1 = ((rdx_1 + 1) >> 1) + rdx_1;
                    }
                    else if (*rbx_3 != rcx_2)
                    {
                        _Size_1 = rbx_3[5];
                        rcx_2 = 0;
                    }
                    else
                    {
                        int64_t rax_3 = operator new(1);
                        rcx_2 = rbx_3[2];
                        rsi_2 = rbx_3[3];
                        *rbx_3 = rax_3;
                        rbx_3[1] = rax_3;
                        _Size_1 = rbx_3[5];
                    }
                    
                    int64_t rsi_3 = rsi_2 - rcx_2;
                    uint64_t _Size = rsi_3 + 1;
                    
                    if (_Size_1 >= _Size)
                        _Size = _Size_1;
                    
                    int64_t rax_6;
                    
                    if (_Size)
                        rax_6 = realloc(rcx_2, _Size);
                    else
                    {
                        free(rcx_2);
                        rax_6 = 0;
                    }
                    
                    rsi_2 = rsi_3 + rax_6;
                    rbx_3[2] = rax_6;
                    rbx_3[3] = rsi_2;
                    rbx_3[4] = rax_6 + _Size;
                }
                
                if (!rsi_2)
                    _wassert(u"stackTop_", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                    "nternal/stack.h", 
                        0x82);
                
                if (rbx_3[4] - rbx_3[3] < 1)
                    _wassert(
                        u"static_cast<std::ptrdiff_t>(sizeof(T) * count) <= (stackEnd_ - stackTop_)", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                    "nternal/stack.h", 0x83);
                
                char* rcx_3 = rbx_3[3];
                rbx_3[3] = &rcx_3[1];
                *rcx_3 = r14_2;
                arg3[1] += 1;
            }
        }
    }
    
    return result;
}

int128_t* sub_140003c40(void* arg1, int64_t* arg2, void* arg3)
{
    char* r14 = *arg2;
    int32_t rcx = *r14;
    
    if (rcx - 0x22 <= 0x59)
        switch (rcx)
        {
            case 0x22:
            {
                char* var_48 = r14;
                int64_t rax_26 = arg2[1];
                
                if (rcx != 0x22)
                    _wassert(u"s.Peek() == '\"'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x3c3);
                
                var_48 = &r14[1];
                void* const var_58 = arg1;
                int32_t var_50 = 0;
                sub_1400034d0(arg1, &var_48, &var_58);
                
                if (!*(arg1 + 0x30))
                {
                    uint64_t rdi_1 = var_50;
                    int32_t rbp_1 = rdi_1 - 1;
                    void* const rbx_1 = var_58;
                    
                    if (*(rbx_1 + 0x18) - *(rbx_1 + 0x10) < rdi_1)
                        _wassert(u"GetSize() >= count * sizeof(T)", 
                            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                        "nternal/stack.h", 
                            0x8b);
                    
                    *(rbx_1 + 0x18) -= rdi_1;
                    void* rbx_2 = *(rbx_1 + 0x18);
                    int32_t* rax_30 = sub_140004550(arg3 + 0x20, 1);
                    
                    if (!*(arg3 + 0x10))
                        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
                    
                    int64_t* rsi_1 = *(arg3 + 0x10);
                    *rax_30 = {0};
                    void* const rax_31 = &data_140018ea0;
                    
                    if (rbx_2)
                        rax_31 = rbx_2;
                    
                    var_58 = rax_31;
                    int32_t var_50_1 = rbp_1;
                    
                    if (!rbx_2 && rbp_1)
                        _wassert(u"str != 0 || len == 0u", 
                            u".\rapidjson\include\rapidjson/document.h", 0x19c);
                    
                    sub_14000d8d0(rax_30, &var_58, rsi_1);
                }
                
                *arg2 = var_48;
                arg2[1] = rax_26;
                return rax_26;
                break;
            }
            case 0x5b:
            {
                /* tailcall */
                return sub_1400014a0(arg1, arg2, arg3);
            }
            case 0x66:
            {
                if (rcx != 0x66)
                    _wassert(u"is.Peek() == 'f'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x373);
                
                *arg2 += 1;
                char* rax_18 = *arg2;
                
                if (*rax_18 == 0x61)
                {
                    *arg2 = &rax_18[1];
                    
                    if (rax_18[1] == 0x6c)
                    {
                        *arg2 = &rax_18[2];
                        
                        if (rax_18[2] == 0x73)
                        {
                            *arg2 = &rax_18[3];
                            
                            if (rax_18[3] == 0x65)
                            {
                                *arg2 = &rax_18[4];
                                int128_t* rax_23 = sub_140004550(arg3 + 0x20, 1);
                                *rax_23 = {0};
                                *(rax_23 + 0xe) = 9;
                                return rax_23;
                            }
                        }
                    }
                }
                
                if (!*(arg1 + 0x30))
                    goto label_140003d10;
                
                _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x37b);
                int64_t rax_25 = *arg2 - arg2[1];
                *(arg1 + 0x30) = 3;
                *(arg1 + 0x38) = rax_25;
                return rax_25;
                break;
            }
            case 0x6e:
            {
                if (rcx != 0x6e)
                    _wassert(u"is.Peek() == 'n'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x359);
                
                *arg2 += 1;
                char* rax_4 = *arg2;
                
                if (*rax_4 == 0x75)
                {
                    *arg2 = &rax_4[1];
                    
                    if (rax_4[1] == 0x6c)
                    {
                        *arg2 = &rax_4[2];
                        
                        if (rax_4[2] == 0x6c)
                        {
                            *arg2 = &rax_4[3];
                            int128_t* rax_8 = sub_140004550(arg3 + 0x20, 1);
                            *rax_8 = {0};
                            return rax_8;
                        }
                    }
                }
                
                if (*(arg1 + 0x30))
                    _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x361);
                
            label_140003d10:
                int64_t rax_10 = *arg2 - arg2[1];
                *(arg1 + 0x30) = 3;
                *(arg1 + 0x38) = rax_10;
                return rax_10;
                break;
            }
            case 0x74:
            {
                if (rcx != 0x74)
                    _wassert(u"is.Peek() == 't'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x366);
                
                *arg2 += 1;
                char* rax_11 = *arg2;
                
                if (*rax_11 == 0x72)
                {
                    *arg2 = &rax_11[1];
                    
                    if (rax_11[1] == 0x75)
                    {
                        *arg2 = &rax_11[2];
                        
                        if (rax_11[2] == 0x65)
                        {
                            *arg2 = &rax_11[3];
                            int128_t* rax_15 = sub_140004550(arg3 + 0x20, 1);
                            *rax_15 = {0};
                            *(rax_15 + 0xe) = 0xa;
                            return rax_15;
                        }
                    }
                }
                
                if (!*(arg1 + 0x30))
                    goto label_140003d10;
                
                _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x36e);
                int64_t rax_17 = *arg2 - arg2[1];
                *(arg1 + 0x30) = 3;
                *(arg1 + 0x38) = rax_17;
                return rax_17;
                break;
            }
            case 0x7b:
            {
                /* tailcall */
                return sub_1400028a0(arg1, arg2, arg3);
            }
        }
    
    /* tailcall */
    return sub_140001a00(arg1, arg2, arg3);
}

char* sub_140004090(void* arg1, int64_t* arg2, void* arg3)
{
    int32_t rcx = *arg2[4];
    char* rax_5;
    
    if (rcx - 0x22 <= 0x59)
        switch (rcx)
        {
            case 0x22:
            {
                if (rcx != 0x22)
                    _wassert(u"s.Peek() == '\"'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x3c3);
                
                sub_14000c9d0(arg2);
                void* var_18 = arg1;
                int32_t var_10_1 = 0;
                char* rax_11 = sub_140003880(arg1, arg2, &var_18);
                
                if (*(arg1 + 0x30))
                    return rax_11;
                
                void* rbx_1 = var_18;
                uint64_t rdi_1 = var_10_1;
                int32_t rbp = rdi_1 - 1;
                
                if (*(rbx_1 + 0x18) - *(rbx_1 + 0x10) < rdi_1)
                    _wassert(u"GetSize() >= count * sizeof(T)", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\i"
                    "nternal/stack.h", 
                        0x8b);
                
                *(rbx_1 + 0x18) -= rdi_1;
                void* rbx_2 = *(rbx_1 + 0x18);
                int128_t* rax_14 = sub_140004550(arg3 + 0x20, 1);
                
                if (!*(arg3 + 0x10))
                    _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
                
                int64_t* rsi_1 = *(arg3 + 0x10);
                void* const rax_15 = &data_140018ea0;
                int32_t var_10_2 = rbp;
                
                if (rbx_2)
                    rax_15 = rbx_2;
                
                var_18 = rax_15;
                *rax_14 = {0};
                
                if (!rbx_2 && rbp)
                    _wassert(u"str != 0 || len == 0u", u".\rapidjson\include\rapidjson/document.h", 
                        0x19c);
                
                return sub_14000d8d0(rax_14, &var_18, rsi_1);
                break;
            }
            case 0x5b:
            {
                /* tailcall */
                return sub_140001690(arg1, arg2, arg3);
            }
            case 0x66:
            {
                if (rcx != 0x66)
                    _wassert(u"is.Peek() == 'f'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x373);
                
                sub_14000c9d0(arg2);
                rax_5 = arg2[4];
                
                if (*rax_5 == 0x61)
                {
                    sub_14000c9d0(arg2);
                    rax_5 = arg2[4];
                    
                    if (*rax_5 == 0x6c)
                    {
                        sub_14000c9d0(arg2);
                        rax_5 = arg2[4];
                        
                        if (*rax_5 == 0x73)
                        {
                            sub_14000c9d0(arg2);
                            rax_5 = arg2[4];
                            
                            if (*rax_5 == 0x65)
                            {
                                sub_14000c9d0(arg2);
                                int128_t* rax_9 = sub_140004550(arg3 + 0x20, 1);
                                *rax_9 = {0};
                                *(rax_9 + 0xe) = 9;
                                return rax_9;
                            }
                        }
                    }
                }
                
                if (!*(arg1 + 0x30))
                    goto label_140004186;
                
                int64_t rax_10 = _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x37b);
                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                *(arg1 + 0x30) = 3;
                return rax_10;
                break;
            }
            case 0x6e:
            {
                if (rcx != 0x6e)
                    _wassert(u"is.Peek() == 'n'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x359);
                
                sub_14000c9d0(arg2);
                rax_5 = arg2[4];
                
                if (*rax_5 == 0x75)
                {
                    sub_14000c9d0(arg2);
                    rax_5 = arg2[4];
                    
                    if (*rax_5 == 0x6c)
                    {
                        sub_14000c9d0(arg2);
                        rax_5 = arg2[4];
                        
                        if (*rax_5 == 0x6c)
                        {
                            sub_14000c9d0(arg2);
                            int128_t* rax_6 = sub_140004550(arg3 + 0x20, 1);
                            *rax_6 = {0};
                            return rax_6;
                        }
                    }
                }
                
                if (*(arg1 + 0x30))
                    rax_5 = _wassert(u"!HasParseError()", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x361);
                
            label_140004186:
                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                *(arg1 + 0x30) = 3;
                return rax_5;
                break;
            }
            case 0x74:
            {
                if (rcx != 0x74)
                    _wassert(u"is.Peek() == 't'", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                        0x366);
                
                sub_14000c9d0(arg2);
                rax_5 = arg2[4];
                
                if (*rax_5 == 0x72)
                {
                    sub_14000c9d0(arg2);
                    rax_5 = arg2[4];
                    
                    if (*rax_5 == 0x75)
                    {
                        sub_14000c9d0(arg2);
                        rax_5 = arg2[4];
                        
                        if (*rax_5 == 0x65)
                        {
                            sub_14000c9d0(arg2);
                            int128_t* rax_7 = sub_140004550(arg3 + 0x20, 1);
                            *rax_7 = {0};
                            *(rax_7 + 0xe) = 0xa;
                            return rax_7;
                        }
                    }
                }
                
                if (!*(arg1 + 0x30))
                    goto label_140004186;
                
                int64_t rax_8 = _wassert(u"!HasParseError()", 
                    u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\reader.h", 
                    0x36e);
                *(arg1 + 0x38) = arg2[6] - arg2[1] + arg2[4];
                *(arg1 + 0x30) = 3;
                return rax_8;
                break;
            }
            case 0x7b:
            {
                /* tailcall */
                return sub_140002c40(arg1, arg2, arg3);
            }
        }
    return sub_1400020a0(arg1, arg2, arg3);
}

int64_t sub_140004550(int64_t* arg1, int64_t arg2)
{
    int64_t rdx = arg1[4];
    int64_t rdi = arg1[3];
    int64_t rsi_1 = arg2 << 4;
    
    if (rsi_1 > rdx - rdi)
    {
        int64_t rcx = arg1[2];
        uint64_t _Size_1;
        
        if (rcx)
        {
            int64_t rdx_1 = rdx - rcx;
            _Size_1 = ((rdx_1 + 1) >> 1) + rdx_1;
        }
        else if (*arg1 != rcx)
        {
            _Size_1 = arg1[5];
            rcx = 0;
        }
        else
        {
            int64_t rax_2 = operator new(1);
            rcx = arg1[2];
            rdi = arg1[3];
            *arg1 = rax_2;
            arg1[1] = rax_2;
            _Size_1 = arg1[5];
        }
        
        int64_t rdi_1 = rdi - rcx;
        uint64_t _Size = rdi_1 + rsi_1;
        
        if (_Size_1 >= _Size)
            _Size = _Size_1;
        
        int64_t rax_5;
        
        if (_Size)
            rax_5 = realloc(rcx, _Size);
        else
        {
            free(rcx);
            rax_5 = 0;
        }
        
        rdi = rdi_1 + rax_5;
        arg1[2] = rax_5;
        arg1[3] = rdi;
        arg1[4] = rax_5 + _Size;
    }
    
    if (!rdi)
        _wassert(u"stackTop_", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x82);
    
    if (rsi_1 > arg1[4] - arg1[3])
        _wassert(u"static_cast<std::ptrdiff_t>(sizeof(T) * count) <= (stackEnd_ - stackTop_)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x83);
    
    int64_t result = arg1[3];
    arg1[3] = rsi_1 + result;
    return result;
}

void* sub_140004670(int64_t* arg1, int64_t arg2, int64_t arg3, int64_t arg4)
{
    if (arg3 > 0x7ffffffffffffff || arg4 > 0x7ffffffffffffff)
        _wassert(
            u"old_n <= (std::numeric_limits<size_t>::max)() / sizeof(T) && new_n <= (std::"
        "numeric_limits<size_t>::max)() / sizeof(T)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\allocators.h", 
            0x1b5);
    
    int64_t rbx_1 = arg4 << 5;
    
    if (!arg2)
        /* tailcall */
        return sub_14000c7a0(arg1, rbx_1);
    
    if (*(arg1[2] + 0x10) <= 0)
        _wassert(u"shared_->refcount > 0", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\allocators.h", 
            0x155);
    
    if (rbx_1)
    {
        int64_t rdi_1 = arg3 << 5;
        
        if (rdi_1 >= rbx_1)
            return arg2;
        
        int64_t* rdx_2 = *arg1[2];
        int64_t rax_3 = rdx_2[1];
        
        if (arg2 == rax_3 - rdi_1 + 0x18 + rdx_2)
        {
            int64_t rcx_6 = rax_3 - rdi_1 + rbx_1;
            
            if (rcx_6 <= *rdx_2)
            {
                rdx_2[1] = rcx_6;
                return arg2;
            }
        }
        
        void* rax_6 = sub_14000c7a0(arg1, rbx_1);
        
        if (rax_6)
        {
            if (rdi_1)
                memcpy(rax_6, arg2, rdi_1);
            
            return rax_6;
        }
    }
    
    return 0;
}

uint64_t sub_140004780(int32_t* arg1, int32_t* arg2)
{
    if (*(arg1 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x54f);
    
    if (!(*(arg2 + 0xe) & 0x400))
        _wassert(u"name.IsString()", u".\rapidjson\include\rapidjson/document.h", 0x550);
    
    int128_t* arg_8;
    sub_140001220(arg1, &arg_8, arg2);
    
    if (*(arg1 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
    
    int64_t rdx_1 = *(arg1 + 8);
    int128_t* rbx_1 = arg_8;
    
    if (rbx_1 == (rdx_1 & 0xffffffffffff) + (*arg1 << 5))
    {
        uint64_t rax_1;
        rax_1 = 0;
        return rax_1;
    }
    
    if (rdx_1 >> 0x30 != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x61c);
    
    if (*arg1 <= 0)
        _wassert(u"data_.o.size > 0", u".\rapidjson\include\rapidjson/document.h", 0x61d);
    
    if (!(*(arg1 + 8) & 0xffffffffffff))
        _wassert(u"GetMembersPointer() != 0", u".\rapidjson\include\rapidjson/document.h", 0x61e);
    
    if (*(arg1 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
    
    int64_t rdx_3 = *(arg1 + 8);
    
    if (rbx_1 >= (rdx_3 & 0xffffffffffff) && rdx_3 >> 0x30 != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
    
    if (rbx_1 < (rdx_3 & 0xffffffffffff) || rbx_1 >= (*(arg1 + 8) & 0xffffffffffff) + (*arg1 << 5))
        _wassert(u"m >= MemberBegin() && m < MemberEnd()", 
            u".\rapidjson\include\rapidjson/document.h", 0x61f);
    
    uint64_t rax_7 = *arg1;
    
    if (rax_7 > 1)
    {
        uint64_t rdx_7 = ((rax_7 - 1) << 5) + (*(arg1 + 8) & 0xffffffffffff);
        
        if (rbx_1 != rdx_7)
        {
            int128_t zmm0_1 = *rdx_7;
            *(rdx_7 + 0xe) = 0;
            *rbx_1 = zmm0_1;
            
            if (&rbx_1[1] != rdx_7 + 0x10)
            {
                zmm0_1 = *(rdx_7 + 0x10);
                *(rdx_7 + 0x1e) = 0;
                rbx_1[1] = zmm0_1;
            }
        }
    }
    
    *arg1 -= 1;
    rax_7 = 1;
    return rax_7;
}

int64_t* sub_140004990(int64_t* arg1, int64_t arg2, int64_t arg3)
{
    void* rcx = arg1[2];
    int64_t r8 = arg1[3];
    
    if (arg3 > r8 - rcx)
        return sub_140005080(arg1, arg3, 0, arg2, arg3);
    
    arg1[2] = rcx + arg3;
    int64_t* rax_3;
    
    if (r8 <= 0xf)
        rax_3 = arg1;
    else
        rax_3 = *arg1;
    
    char* rbx = rcx + rax_3;
    memmove(rbx, arg2, arg3);
    rbx[arg3] = 0;
    return arg1;
}

int64_t* sub_140004a20(int64_t* arg1, int64_t arg2, int64_t arg3)
{
    int64_t rbp = arg1[3];
    
    if (arg3 > rbp)
    {
        int64_t rdi_1 = 0x7fffffffffffffff;
        
        if (arg3 > 0x7fffffffffffffff)
        {
            sub_140010920();
            /* no return */
        }
        
        int64_t rcx_2 = arg3 | 0xf;
        uint64_t rdx_1;
        
        if (rcx_2 <= 0x7fffffffffffffff)
            rdx_1 = rbp >> 1;
        
        char* r14_1;
        uint64_t rcx_3;
        
        if (rcx_2 > 0x7fffffffffffffff || rbp > 0x7fffffffffffffff - rdx_1)
        {
            rcx_3 = -0x7fffffffffffffd9;
        label_140004ad9:
            int64_t rax_4 = operator new(rcx_3);
            
            if (!rax_4)
                trap(0xd);
            
            r14_1 = (rax_4 + 0x27) & 0xffffffffffffffe0;
            *(r14_1 - 8) = rax_4;
        }
        else
        {
            int64_t rax_2 = rdx_1 + rbp;
            rdi_1 = rcx_2;
            
            if (rcx_2 < rax_2)
                rdi_1 = rax_2;
            
            if (rdi_1 != -1)
            {
                if (rdi_1 + 1 >= 0x1000)
                {
                    rcx_3 = rdi_1 + 0x28;
                    
                    if (rcx_3 > rdi_1 + 1)
                        goto label_140004ad9;
                    
                    stdext::threads::_Throw_lock_error();
                    /* no return */
                }
                
                r14_1 = operator new(rdi_1 + 1);
            }
            else
                r14_1 = nullptr;
        }
        arg1[2] = arg3;
        arg1[3] = rdi_1;
        memcpy(r14_1, arg2, arg3);
        r14_1[arg3] = 0;
        
        if (rbp > 0xf)
        {
            void* rcx_6 = *arg1;
            void* rax_6;
            
            if (rbp + 1 < 0x1000)
                rax_6 = rcx_6;
            else
            {
                rax_6 = *(rcx_6 - 8);
                
                if (rcx_6 - rax_6 - 8 > 0x1f)
                    trap(0xd);
            }
            
            sub_140014cdc(rax_6);
        }
        
        *arg1 = r14_1;
    }
    else
    {
        char* rdi;
        
        if (rbp <= 0xf)
            rdi = arg1;
        else
            rdi = *arg1;
        
        arg1[2] = arg3;
        memmove(rdi, arg2, arg3);
        rdi[arg3] = 0;
    }
    
    return arg1;
}

int64_t sub_140004b90(char** arg1, int64_t arg2, char* arg3)
{
    int64_t rsi = 0x7fffffffffffffff;
    
    if (arg3 > 0x7fffffffffffffff)
    {
        sub_140010920();
        /* no return */
    }
    
    if (arg3 <= 0xf)
    {
        arg1[2] = arg3;
        arg1[3] = 0xf;
        int64_t rax = memcpy(arg1, arg2, arg3);
        *(arg3 + arg1) = 0;
        return rax;
    }
    
    int64_t rax_2 = arg3 | 0xf;
    char* rdi;
    uint64_t rax_3;
    
    if (rax_2 <= 0x7fffffffffffffff)
    {
        rsi = rax_2;
        
        if (rax_2 < 0x16)
            rsi = 0x16;
        
        if (rsi != -1)
        {
            if (rsi + 1 >= 0x1000)
            {
                rax_3 = rsi + 0x28;
                
                if (rax_3 > rsi + 1)
                    goto label_140004bfa;
                
                stdext::threads::_Throw_lock_error();
                /* no return */
            }
            
            rdi = operator new(rsi + 1);
        }
        else
            rdi = nullptr;
    }
    else
    {
        rax_3 = -0x7fffffffffffffd9;
    label_140004bfa:
        int64_t rax_4 = operator new(rax_3);
        
        if (!rax_4)
            trap(0xd);
        
        rdi = (rax_4 + 0x27) & 0xffffffffffffffe0;
        *(rdi - 8) = rax_4;
    }
    *arg1 = rdi;
    arg1[2] = arg3;
    arg1[3] = rsi;
    int64_t rax_6 = memcpy(rdi, arg2, arg3);
    *(rdi + arg3) = 0;
    return rax_6;
}

int64_t* sub_140004c90(int64_t* arg1, int64_t arg2, int64_t* arg3)
{
    int64_t rbp = *arg1;
    int64_t r9_2 = (arg1[1] - rbp) >> 3;
    
    if (r9_2 == 0x1fffffffffffffff)
    {
        sub_140010940();
        /* no return */
    }
    
    int64_t rcx_2 = (arg1[2] - rbp) >> 3;
    uint64_t rdx_1 = rcx_2 >> 1;
    
    if (rcx_2 <= 0x1fffffffffffffff - rdx_1)
    {
        int64_t rax_1 = rcx_2 + rdx_1;
        int64_t rsi_1 = r9_2 + 1;
        
        if (rax_1 >= r9_2 + 1)
            rsi_1 = rax_1;
        
        if (rsi_1 <= 0x1fffffffffffffff)
        {
            int64_t rsi_2 = rsi_1 << 3;
            void* rbx_1;
            
            if (!rsi_2)
            {
                rbx_1 = nullptr;
            label_140004d6c:
                int64_t* result = rbx_1 + ((arg2 - rbp) >> 3 << 3);
                *result = *arg3;
                void* rcx_9 = rbx_1;
                int64_t r8 = arg1[1];
                int64_t rdx_2 = *arg1;
                uint32_t count;
                
                if (arg2 != r8)
                {
                    memmove(rcx_9, rdx_2, arg2 - rdx_2);
                    rcx_9 = &result[1];
                    count = arg1[1] - arg2;
                    rdx_2 = arg2;
                }
                else
                    count = r8 - rdx_2;
                
                memmove(rcx_9, rdx_2, count);
                void* rcx_10 = *arg1;
                
                if (!rcx_10)
                    goto label_140004dfa;
                
                void* rax_7;
                
                if ((arg1[2] - rcx_10) >> 3 << 3 >= 0x1000)
                {
                    rax_7 = *(rcx_10 - 8);
                    
                    if (rcx_10 - rax_7 - 8 <= 0x1f)
                        goto label_140004df1;
                    
                    trap(0xd);
                }
                
                rax_7 = rcx_10;
            label_140004df1:
                sub_140014cdc(rax_7);
            label_140004dfa:
                *arg1 = rbx_1;
                arg1[1] = rbx_1 + ((r9_2 + 1) << 3);
                arg1[2] = rsi_2 + rbx_1;
                return result;
            }
            
            if (rsi_2 < 0x1000)
            {
                rbx_1 = operator new(rsi_2);
                goto label_140004d6c;
            }
            
            if (rsi_2 + 0x27 > rsi_2)
            {
                int64_t rax_2 = operator new(rsi_2 + 0x27);
                
                if (!rax_2)
                    trap(0xd);
                
                rbx_1 = (rax_2 + 0x27) & 0xffffffffffffffe0;
                *(rbx_1 - 8) = rax_2;
                goto label_140004d6c;
            }
        }
    }
    
    stdext::threads::_Throw_lock_error();
    /* no return */
}

int64_t* sub_140004e40(void* arg1, int64_t* arg2, int64_t* arg3, int64_t arg4)
{
    int64_t rax = *(arg1 + 8);
    int64_t* rdx_3 = ((*(arg1 + 0x30) & arg4) << 4) + *(arg1 + 0x18);
    int64_t* rbx = rdx_3[1];
    
    if (rbx == rax)
    {
        *arg2 = rax;
        arg2[1] = 0;
        return arg2;
    }
    
    int64_t rbp = *rdx_3;
    uint64_t count = arg3[2];
    int64_t r15 = arg3[3];
    
    while (true)
    {
        int64_t* buffer2 = &rbx[2];
        
        if (rbx[5] > 0xf)
            buffer2 = *buffer2;
        
        int64_t* buffer1;
        
        if (r15 <= 0xf)
            buffer1 = arg3;
        else
            buffer1 = *arg3;
        
        int32_t rax_2;
        
        if (count == rbx[4] && count)
            rax_2 = memcmp(buffer1, buffer2, count);
        
        if (count == rbx[4] && (!count || !rax_2))
        {
            *arg2 = *rbx;
            arg2[1] = rbx;
            return arg2;
        }
        
        if (rbx == rbp)
        {
            *arg2 = rbx;
            arg2[1] = 0;
            return arg2;
        }
        
        rbx = rbx[1];
    }
}

int64_t* sub_140004f10(int64_t* arg1, int64_t arg2, int64_t arg3, char arg4)
{
    char* r14 = arg1[2];
    int64_t rbx = 0x7fffffffffffffff;
    
    if (0x7fffffffffffffff - r14 < arg2)
    {
        sub_140010920();
        /* no return */
    }
    
    void* r12 = &r14[arg2];
    int64_t r15 = arg1[3];
    int64_t rcx_1 = r12 | 0xf;
    uint64_t rdx_1;
    
    if (rcx_1 <= 0x7fffffffffffffff)
        rdx_1 = r15 >> 1;
    
    uint64_t rcx_2;
    void* rdi_1;
    
    if (rcx_1 <= 0x7fffffffffffffff && r15 <= 0x7fffffffffffffff - rdx_1)
    {
        int64_t rax_2 = r15 + rdx_1;
        rbx = rcx_1;
        
        if (rcx_1 < rax_2)
            rbx = rax_2;
        
        if (rbx == -1)
        {
            rdi_1 = nullptr;
            goto label_140004fd4;
        }
        
        if (rbx + 1 < 0x1000)
        {
            rdi_1 = operator new(rbx + 1);
            goto label_140004fd4;
        }
        
        rcx_2 = rbx + 0x28;
        
        if (rcx_2 > rbx + 1)
            goto label_140004fb1;
        
        stdext::threads::_Throw_lock_error();
        /* no return */
    }
    
    rcx_2 = -0x7fffffffffffffd9;
label_140004fb1:
    int64_t rax_4 = operator new(rcx_2);
    
    if (rax_4)
    {
        rdi_1 = (rax_4 + 0x27) & 0xffffffffffffffe0;
        *(rdi_1 - 8) = rax_4;
    label_140004fd4:
        arg1[2] = r12;
        uint32_t count = r14;
        arg1[3] = rbx;
        
        if (r15 <= 0xf)
        {
            memcpy(rdi_1, arg1, count);
            *(r14 + rdi_1) = arg4;
            *(r14 + rdi_1 + 1) = 0;
            *arg1 = rdi_1;
            return arg1;
        }
        
        void* rbx_1 = *arg1;
        memcpy(rdi_1, rbx_1, count);
        *(r14 + rdi_1) = arg4;
        *(r14 + rdi_1 + 1) = 0;
        
        if (r15 + 1 < 0x1000)
        {
            sub_140014cdc(rbx_1);
            *arg1 = rdi_1;
            return arg1;
        }
        
        int64_t rcx_5 = *(rbx_1 - 8);
        
        if (rbx_1 - rcx_5 - 8 <= 0x1f)
        {
            sub_140014cdc(rcx_5);
            *arg1 = rdi_1;
            return arg1;
        }
    }
    
    trap(0xd);
}

int64_t* sub_140005080(int64_t* arg1, int64_t arg2, int64_t arg3, int64_t arg4, int64_t arg5)
{
    void* r14 = arg1[2];
    int64_t rbx = 0x7fffffffffffffff;
    
    if (0x7fffffffffffffff - r14 < arg2)
    {
        sub_140010920();
        /* no return */
    }
    
    void* rbp = r14 + arg2;
    int64_t r15 = arg1[3];
    int64_t rcx_1 = rbp | 0xf;
    uint64_t rdx_1;
    
    if (rcx_1 <= 0x7fffffffffffffff)
        rdx_1 = r15 >> 1;
    
    uint64_t rcx_2;
    void* rdi_1;
    
    if (rcx_1 <= 0x7fffffffffffffff && r15 <= 0x7fffffffffffffff - rdx_1)
    {
        int64_t rax_2 = r15 + rdx_1;
        rbx = rcx_1;
        
        if (rcx_1 < rax_2)
            rbx = rax_2;
        
        if (rbx == -1)
        {
            rdi_1 = nullptr;
            goto label_140005146;
        }
        
        if (rbx + 1 < 0x1000)
        {
            rdi_1 = operator new(rbx + 1);
            goto label_140005146;
        }
        
        rcx_2 = rbx + 0x28;
        
        if (rcx_2 > rbx + 1)
            goto label_140005123;
        
        stdext::threads::_Throw_lock_error();
        /* no return */
    }
    
    rcx_2 = -0x7fffffffffffffd9;
label_140005123:
    int64_t rax_4 = operator new(rcx_2);
    
    if (rax_4)
    {
        rdi_1 = (rax_4 + 0x27) & 0xffffffffffffffe0;
        *(rdi_1 - 8) = rax_4;
    label_140005146:
        arg1[2] = rbp;
        char* r12_1 = r14 + rdi_1;
        uint32_t count = r14;
        arg1[3] = rbx;
        
        if (r15 <= 0xf)
        {
            memcpy(rdi_1, arg1, count);
            memcpy(r12_1, arg4, arg5);
            r12_1[arg5] = 0;
            *arg1 = rdi_1;
            return arg1;
        }
        
        void* rbx_1 = *arg1;
        memcpy(rdi_1, rbx_1, count);
        memcpy(r12_1, arg4, arg5);
        r12_1[arg5] = 0;
        
        if (r15 + 1 < 0x1000)
        {
            sub_140014cdc(rbx_1);
            *arg1 = rdi_1;
            return arg1;
        }
        
        int64_t rcx_6 = *(rbx_1 - 8);
        
        if (rbx_1 - rcx_6 - 8 <= 0x1f)
        {
            sub_140014cdc(rcx_6);
            *arg1 = rdi_1;
            return arg1;
        }
    }
    
    trap(0xd);
}

int64_t* sub_140005210(int64_t* arg1, int64_t arg2, int64_t arg3, int64_t arg4, uint16_t arg5)
{
    void* r15 = arg1[2];
    int64_t rdi = 0x7ffffffffffffffe;
    
    if (0x7ffffffffffffffe - r15 < arg2)
    {
        sub_140010920();
        /* no return */
    }
    
    void* rbx = r15 + arg2;
    int64_t r12 = arg1[3];
    int64_t rcx_1 = rbx | 7;
    uint64_t rdx_1;
    
    if (rcx_1 <= 0x7ffffffffffffffe)
        rdx_1 = r12 >> 1;
    
    uint64_t rcx_3;
    void* rsi_1;
    
    if (rcx_1 > 0x7ffffffffffffffe || r12 > 0x7ffffffffffffffe - rdx_1)
    {
        rcx_3 = -2;
    label_1400052aa:
        
        if (rcx_3 < 0x1000)
        {
            rsi_1 = operator new(rcx_3);
        label_1400052e7:
            arg1[3] = rdi;
            void* r8 = r15 * 2;
            arg1[2] = rbx;
            void* rdi_1 = r8 + rsi_1;
            
            if (r12 <= 7)
            {
                memcpy(rsi_1, arg1, r8);
                int64_t rcx_13;
                int64_t rdi_3;
                
                if (arg4)
                    rdi_3 = __memfill_u16(rdi_1, arg5, arg4);
                *(rsi_1 + ((r15 + arg4) << 1)) = 0;
                *arg1 = rsi_1;
                return arg1;
            }
            
            void* rbx_1 = *arg1;
            memcpy(rsi_1, rbx_1, r8);
            int64_t rcx_7;
            int64_t rdi_2;
            
            if (arg4)
                rdi_2 = __memfill_u16(rdi_1, arg5, arg4);
            *(rsi_1 + ((r15 + arg4) << 1)) = 0;
            
            if ((r12 << 1) + 2 < 0x1000)
            {
                sub_140014cdc(rbx_1);
                *arg1 = rsi_1;
                return arg1;
            }
            
            int64_t rcx_9 = *(rbx_1 - 8);
            
            if (rbx_1 - rcx_9 - 8 > 0x1f)
                trap(0xd);
            
            sub_140014cdc(rcx_9);
            *arg1 = rsi_1;
            return arg1;
        }
        
        if (rcx_3 + 0x27 > rcx_3)
        {
            int64_t rax_4 = operator new(rcx_3 + 0x27);
            
            if (!rax_4)
                trap(0xd);
            
            rsi_1 = (rax_4 + 0x27) & 0xffffffffffffffe0;
            *(rsi_1 - 8) = rax_4;
            goto label_1400052e7;
        }
    }
    else
    {
        int64_t rax_2 = r12 + rdx_1;
        rdi = rcx_1;
        
        if (rcx_1 < rax_2)
            rdi = rax_2;
        
        if (rdi + 1 <= 0x7fffffffffffffff)
        {
            rcx_3 = (rdi + 1) * 2;
            
            if (rdi + 1 != -((rdi + 1)))
                goto label_1400052aa;
            
            rsi_1 = nullptr;
            goto label_1400052e7;
        }
    }
    stdext::threads::_Throw_lock_error();
    /* no return */
}

int64_t* sub_1400053c0(int64_t* arg1, int64_t arg2, int64_t arg3, uint64_t arg4, char arg5)
{
    void* r14 = arg1[2];
    int64_t rbx = 0x7fffffffffffffff;
    
    if (0x7fffffffffffffff - r14 < arg2)
    {
        sub_140010920();
        /* no return */
    }
    
    void* rbp = r14 + arg2;
    int64_t r15 = arg1[3];
    int64_t rcx_1 = rbp | 0xf;
    uint64_t rdx_1;
    
    if (rcx_1 <= 0x7fffffffffffffff)
        rdx_1 = r15 >> 1;
    
    uint64_t rcx_2;
    void* rdi_1;
    
    if (rcx_1 <= 0x7fffffffffffffff && r15 <= 0x7fffffffffffffff - rdx_1)
    {
        int64_t rax_2 = r15 + rdx_1;
        rbx = rcx_1;
        
        if (rcx_1 < rax_2)
            rbx = rax_2;
        
        if (rbx == -1)
        {
            rdi_1 = nullptr;
            goto label_140005486;
        }
        
        if (rbx + 1 < 0x1000)
        {
            rdi_1 = operator new(rbx + 1);
            goto label_140005486;
        }
        
        rcx_2 = rbx + 0x28;
        
        if (rcx_2 > rbx + 1)
            goto label_140005463;
        
        stdext::threads::_Throw_lock_error();
        /* no return */
    }
    
    rcx_2 = -0x7fffffffffffffd9;
label_140005463:
    int64_t rax_4 = operator new(rcx_2);
    
    if (rax_4)
    {
        rdi_1 = (rax_4 + 0x27) & 0xffffffffffffffe0;
        *(rdi_1 - 8) = rax_4;
    label_140005486:
        arg1[2] = rbp;
        void* r12_1 = r14 + rdi_1;
        int32_t c = arg5;
        uint32_t count = r14;
        arg1[3] = rbx;
        
        if (r15 <= 0xf)
        {
            memcpy(rdi_1, arg1, count);
            memset(r12_1, c, arg4);
            *(r12_1 + arg4) = 0;
            *arg1 = rdi_1;
            return arg1;
        }
        
        void* rbx_1 = *arg1;
        memcpy(rdi_1, rbx_1, count);
        memset(r12_1, c, arg4);
        *(r12_1 + arg4) = 0;
        
        if (r15 + 1 < 0x1000)
        {
            sub_140014cdc(rbx_1);
            *arg1 = rdi_1;
            return arg1;
        }
        
        int64_t rcx_6 = *(rbx_1 - 8);
        
        if (rbx_1 - rcx_6 - 8 <= 0x1f)
        {
            sub_140014cdc(rcx_6);
            *arg1 = rdi_1;
            return arg1;
        }
    }
    
    trap(0xd);
}

int64_t* sub_140005550(int32_t* arg1, int64_t* arg2, void** arg3)
{
    void** rbx = arg3;
    int64_t r9 = arg3[2];
    
    if (arg3[3] > 0xf)
        arg3 = *arg3;
    
    int64_t rdi = -0x340d631b7bdddcdb;
    int64_t rcx = 0;
    
    if (r9)
    {
        do
        {
            rdi = (rdi ^ *(arg3 + rcx)) * 0x100000001b3;
            rcx += 1;
        } while (rcx < r9);
    }
    
    int64_t* var_58;
    sub_140004e40(arg1, &var_58, rbx, rdi);
    int64_t var_50;
    
    if (!var_50)
    {
        if (*(arg1 + 0x10) == 0x333333333333333)
        {
            std::_Xlength_error("unordered_map/set too long");
            /* no return */
        }
        
        int64_t* rsi_1 = &arg1[2];
        int64_t* var_68_1 = rsi_1;
        int64_t var_60_1 = 0;
        int64_t* rax_3 = operator new(0x50);
        int64_t* var_60_2 = rax_3;
        sub_1400060e0(&rax_3[2], rbx);
        *(rax_3 + 0x30) = {0};
        rax_3[8] = 0;
        rax_3[9] = 0xf;
        rax_3[6] = 0;
        int64_t rcx_3 = *(arg1 + 0x10);
        int32_t zmm0_1;
        
        if (rcx_3 + 1 < 0)
        {
            zmm0_1 = (rcx_3 + 1) >> 1 | ((rcx_3 + 1) & 1);
            zmm0_1 = zmm0_1 + zmm0_1;
        }
        else
            zmm0_1 = rcx_3 + 1;
        
        int64_t rcx_6 = *(arg1 + 0x38);
        int32_t zmm1;
        
        if (rcx_6 < 0)
        {
            zmm1 = rcx_6 >> 1 | (rcx_6 & 1);
            zmm1 = zmm1 + zmm1;
        }
        else
            zmm1 = rcx_6;
        
        int64_t* rdx_2;
        
        if (zmm0_1 / zmm1 <= *arg1)
            rdx_2 = var_58;
        else
        {
            sub_140010490(arg1);
            int64_t rcx_10 = rdi & *(arg1 + 0x30);
            int64_t r8_1 = *(arg1 + 0x18);
            int64_t* rbx_1 = *(r8_1 + rcx_10 * 0x10 + 8);
            rdx_2 = *rsi_1;
            
            if (rbx_1 != rdx_2)
            {
                int64_t r12_1 = *(r8_1 + rcx_10 * 0x10);
                uint64_t count = rax_3[4];
                
                while (true)
                {
                    void** buffer2 = &rbx_1[2];
                    int64_t rax_12 = buffer2[2];
                    
                    if (buffer2[3] > 0xf)
                        buffer2 = *buffer2;
                    
                    void* buffer1;
                    
                    if (rax_3[5] <= 0xf)
                        buffer1 = &rax_3[2];
                    else
                        buffer1 = rax_3[2];
                    
                    if (count == rax_12)
                    {
                        int32_t rax_13;
                        
                        if (count)
                            rax_13 = memcmp(buffer1, buffer2, count);
                        
                        if (!count || !rax_13)
                        {
                            rdx_2 = *rbx_1;
                            rsi_1 = &arg1[2];
                            break;
                        }
                    }
                    
                    if (rbx_1 == r12_1)
                    {
                        rdx_2 = rbx_1;
                        rsi_1 = &arg1[2];
                        break;
                    }
                    
                    rbx_1 = rbx_1[1];
                }
            }
        }
        
        int64_t** r8_3 = rdx_2[1];
        *(arg1 + 0x10) += 1;
        *rax_3 = rdx_2;
        rax_3[1] = r8_3;
        *r8_3 = rax_3;
        rdx_2[1] = rax_3;
        int64_t rcx_12 = *(arg1 + 0x18);
        int64_t rax_16 = (*(arg1 + 0x30) & rdi) * 2;
        int64_t r9_2 = *(rcx_12 + (rax_16 << 3));
        
        if (r9_2 == *rsi_1)
        {
            *(rcx_12 + (rax_16 << 3)) = rax_3;
            *(rcx_12 + (rax_16 << 3) + 8) = rax_3;
        }
        else if (r9_2 == rdx_2)
            *(rcx_12 + (rax_16 << 3)) = rax_3;
        else if (*(rcx_12 + (rax_16 << 3) + 8) == r8_3)
            *(rcx_12 + (rax_16 << 3) + 8) = rax_3;
        
        *arg2 = rax_3;
        arg2[1] = 1;
    }
    else
    {
        *arg2 = var_50;
        arg2[1] = 0;
    }
    
    return arg2;
}

int64_t* sub_1400057a0(int32_t* arg1, int64_t* arg2, void** arg3)
{
    void** rbx = arg3;
    int64_t r9 = arg3[2];
    
    if (arg3[3] > 0xf)
        arg3 = *arg3;
    
    int64_t rdi = -0x340d631b7bdddcdb;
    int64_t rcx = 0;
    
    if (r9)
    {
        do
        {
            rdi = (rdi ^ *(arg3 + rcx)) * 0x100000001b3;
            rcx += 1;
        } while (rcx < r9);
    }
    
    int64_t* var_58;
    sub_140004e40(arg1, &var_58, rbx, rdi);
    int64_t var_50;
    
    if (!var_50)
    {
        if (*(arg1 + 0x10) == 0x333333333333333)
        {
            std::_Xlength_error("unordered_map/set too long");
            /* no return */
        }
        
        int64_t* rsi_1 = &arg1[2];
        int64_t* var_68_1 = rsi_1;
        int64_t var_60_1 = 0;
        int64_t* rax_3 = operator new(0x50);
        int64_t* var_60_2 = rax_3;
        *(rax_3 + 0x10) = {0};
        __builtin_memset(&rax_3[4], 0, 0x11);
        *(rax_3 + 0x10) = *rbx;
        *(rax_3 + 0x20) = *(rbx + 0x10);
        rbx[2] = 0;
        rbx[3] = 0xf;
        *rbx = nullptr;
        *(rax_3 + 0x30) = {0};
        rax_3[8] = 0;
        rax_3[9] = 0xf;
        int64_t rcx_2 = *(arg1 + 0x10);
        int128_t zmm0_1;
        
        if (rcx_2 + 1 < 0)
        {
            zmm0_1 = (rcx_2 + 1) >> 1 | ((rcx_2 + 1) & 1);
            zmm0_1 = zmm0_1 + zmm0_1;
        }
        else
            zmm0_1 = rcx_2 + 1;
        
        int64_t rcx_5 = *(arg1 + 0x38);
        int128_t zmm1;
        
        if (rcx_5 < 0)
        {
            zmm1 = rcx_5 >> 1 | (rcx_5 & 1);
            zmm1 = zmm1 + zmm1;
        }
        else
            zmm1 = rcx_5;
        
        zmm0_1 = zmm0_1 / zmm1;
        int64_t* rdx_1;
        
        if (zmm0_1 <= *arg1)
            rdx_1 = var_58;
        else
        {
            sub_140010490(arg1);
            int64_t rcx_9 = rdi & *(arg1 + 0x30);
            int64_t r8_1 = *(arg1 + 0x18);
            int64_t* rbx_1 = *(r8_1 + rcx_9 * 0x10 + 8);
            rdx_1 = *rsi_1;
            
            if (rbx_1 != rdx_1)
            {
                int64_t r13_1 = *(r8_1 + rcx_9 * 0x10);
                uint64_t count = rax_3[4];
                
                while (true)
                {
                    void** buffer2 = &rbx_1[2];
                    int64_t rax_12 = buffer2[2];
                    
                    if (buffer2[3] > 0xf)
                        buffer2 = *buffer2;
                    
                    void* buffer1;
                    
                    if (rax_3[5] <= 0xf)
                        buffer1 = &rax_3[2];
                    else
                        buffer1 = rax_3[2];
                    
                    if (count == rax_12)
                    {
                        int32_t rax_13;
                        
                        if (count)
                            rax_13 = memcmp(buffer1, buffer2, count);
                        
                        if (!count || !rax_13)
                        {
                            rdx_1 = *rbx_1;
                            rsi_1 = &arg1[2];
                            break;
                        }
                    }
                    
                    if (rbx_1 == r13_1)
                    {
                        rdx_1 = rbx_1;
                        rsi_1 = &arg1[2];
                        break;
                    }
                    
                    rbx_1 = rbx_1[1];
                }
            }
        }
        
        int64_t** r8_3 = rdx_1[1];
        *(arg1 + 0x10) += 1;
        *rax_3 = rdx_1;
        rax_3[1] = r8_3;
        *r8_3 = rax_3;
        rdx_1[1] = rax_3;
        int64_t rcx_11 = *(arg1 + 0x18);
        int64_t rax_16 = (*(arg1 + 0x30) & rdi) * 2;
        int64_t r9_2 = *(rcx_11 + (rax_16 << 3));
        
        if (r9_2 == *rsi_1)
        {
            *(rcx_11 + (rax_16 << 3)) = rax_3;
            *(rcx_11 + (rax_16 << 3) + 8) = rax_3;
        }
        else if (r9_2 == rdx_1)
            *(rcx_11 + (rax_16 << 3)) = rax_3;
        else if (*(rcx_11 + (rax_16 << 3) + 8) == r8_3)
            *(rcx_11 + (rax_16 << 3) + 8) = rax_3;
        
        *arg2 = rax_3;
        arg2[1] = 1;
    }
    else
    {
        *arg2 = var_50;
        arg2[1] = 0;
    }
    
    return arg2;
}

void* sub_140005a10(int64_t* arg1, int64_t arg2, int64_t* arg3)
{
    void* result = nullptr;
    int64_t* i = arg1;
    uint64_t rdx_2 = (arg2 - arg1 + 7) >> 3;
    
    if (arg1 > arg2)
        rdx_2 = 0;
    
    if (rdx_2 >= 2)
    {
        if (arg1 <= arg3)
            result = &arg1[-1 + rdx_2];
        
        if (arg1 > arg3 || result < arg3)
        {
            result = *arg3;
            int64_t rcx_2;
            int64_t rdi_2;
            rdi_2 = __memfill_u64(i, result, (rdx_2 & 0xfffffffffffffffe) << 3 >> 3);
            i = &i[rdx_2 & 0xfffffffffffffffe];
        }
    }
    
    for (; i != arg2; i = &i[1])
    {
        result = *arg3;
        *i = result;
    }
    
    return result;
}

int64_t* sub_140005aa0(int64_t* arg1, int64_t* arg2, char arg3)
{
    int64_t* arg_8 = arg1;
    int32_t _State = 0;
    int32_t var_48 = 0;
    int64_t r14;
    r14 = 0;
    char arg_20 = 0;
    int64_t* var_40 = arg1;
    class std::basic_streambuf<unsigned short>* rax_1 = std::ios::rdbuf(*(*arg1 + 4) + arg1);
    
    if (rax_1)
    {
        struct std::basic_streambuf<unsigned short>::VTable* vtable = rax_1->vtable;
        vtable->_Lock(rax_1, vtable);
    }
    
    uint8_t rax_2 = std::istream::_Ipfx(arg1, 1);
    uint8_t var_38 = rax_2;
    
    if (rax_2)
    {
        arg2[2] = 0;
        int64_t* rax_3 = arg2;
        
        if (arg2[3] > 0xf)
            rax_3 = *arg2;
        
        *rax_3 = 0;
        std::ios::rdbuf(*(*arg1 + 4) + arg1);
        int32_t r9_1 = std::streambuf::sgetc();
        
        while (true)
        {
            if (r9_1 != 0xffffffff)
            {
                if (r9_1 == arg3)
                {
                    r14 = 1;
                    arg_20 = 1;
                    std::ios::rdbuf(*(*arg1 + 4) + arg1);
                    std::streambuf::sbumpc();
                    break;
                }
                
                char* rcx_8 = arg2[2];
                
                if (rcx_8 < 0x7fffffffffffffff)
                {
                    int64_t rdx_1 = arg2[3];
                    
                    if (rcx_8 >= rdx_1)
                        sub_140004f10(arg2, 1, 0, r9_1);
                    else
                    {
                        arg2[2] = &rcx_8[1];
                        
                        if (rdx_1 <= 0xf)
                        {
                            *(rcx_8 + arg2) = r9_1;
                            *(rcx_8 + arg2 + 1) = 0;
                        }
                        else
                        {
                            int64_t rax_8 = *arg2;
                            rcx_8[rax_8] = r9_1;
                            rcx_8[rax_8 + 1] = 0;
                        }
                    }
                    
                    r14 = 1;
                    arg_20 = 1;
                    std::ios::rdbuf(*(*arg1 + 4) + arg1);
                    r9_1 = std::streambuf::snextc();
                    continue;
                }
                else
                    _State = 2;
            }
            else
                _State = 1;
            
            int32_t _State_1 = _State;
            break;
        }
    }
    
    if (!rax_2 || !r14)
        _State |= 2;
    
    std::ios::setstate(*(*arg1 + 4) + arg1, _State, 0);
    class std::basic_streambuf<unsigned short>* rax_14 = std::ios::rdbuf(*(*arg1 + 4) + arg1);
    
    if (rax_14)
    {
        struct std::basic_streambuf<unsigned short>::VTable* vtable_1 = rax_14->vtable;
        vtable_1->_Unlock(rax_14, vtable_1);
    }
    
    return arg1;
}

BOOL sub_140005c90(HANDLE arg1, int64_t arg2, char arg3)
{
    char buffer = arg3;
    uint64_t numberOfBytesWritten;
    BOOL result;
    
    if (WriteProcessMemory(arg1, arg2, &buffer, 1, &numberOfBytesWritten)
        && numberOfBytesWritten == 1)
    {
        result = 1;
        return result;
    }
    
    result = 0;
    return result;
}

class std::locale::facet* sub_140005cd0(class std::locale* arg1)
{
    class std::_Lockit arg_10;
    std::_Lockit::_Lockit(&arg_10, 0);
    class std::locale::facet* _Ppf = data_140021938;
    class std::locale::facet* _Ppf_2;
    
    if (!*std::codecvt<char, char, struct _Mbstatet>::id)
    {
        std::_Lockit::_Lockit(&_Ppf_2, 0);
        
        if (!*std::codecvt<char, char, struct _Mbstatet>::id)
        {
            *std::locale::id::_Id_cnt += 1;
            *std::codecvt<char, char, struct _Mbstatet>::id = *std::locale::id::_Id_cnt;
        }
        
        std::_Lockit::~_Lockit(&_Ppf_2);
    }
    
    int64_t rsi = *std::codecvt<char, char, struct _Mbstatet>::id;
    class std::locale::_Locimp* _Ptr = arg1->_Ptr;
    class std::locale::facet* result;
    
    if (rsi >= _Ptr->_Facetcount)
    {
        result = nullptr;
    label_140005d60:
        
        if (!_Ptr->_Xparent)
            goto label_140005d79;
        
        class std::locale::_Locimp* rax_2 = std::locale::_Getgloballocale();
        
        if (rsi >= rax_2->_Facetcount)
        {
        label_140005d7e:
            result = _Ppf;
            
            if (!result)
            {
                if (std::codecvt<char, char, struct _Mbstatet>::_Getcat(&_Ppf, arg1) == -1)
                {
                    __scrt_throw_std_bad_alloc();
                    /* no return */
                }
                
                class std::locale::facet* _Ppf_1 = _Ppf;
                _Ppf_2 = _Ppf_1;
                sub_140014c48(_Ppf_1);
                _Ppf_1->vtable->_Incref(_Ppf_1);
                result = _Ppf;
                data_140021938 = result;
            }
        }
        else
        {
            result = rax_2->_Facetvec[rsi];
        label_140005d79:
            
            if (!result)
                goto label_140005d7e;
        }
    }
    else
    {
        result = _Ptr->_Facetvec[rsi];
        
        if (!result)
            goto label_140005d60;
    }
    
    std::_Lockit::~_Lockit(&arg_10);
    return result;
}

int64_t* sub_140005df0(int64_t* arg1, int64_t arg2, int64_t arg3)
{
    *arg1 = arg2;
    int64_t rax_1;
    
    if (!arg3)
    {
        rax_1 = operator new(1);
        arg1[1] = rax_1;
        
        if (rax_1)
            rax_1 = malloc(0x38);
    }
    else
    {
        arg1[1] = arg3;
        rax_1 = malloc(0x38);
    }
    
    bool cond:0 = arg1[1];
    arg1[2] = rax_1;
    
    if (!cond:0)
        _wassert(u"baseAllocator_ != 0", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\allocators.h", 
            0xaf);
    
    if (!arg1[2])
        _wassert(u"shared_ != 0", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\allocators.h", 
            0xb0);
    
    int64_t rax_2;
    
    if (!arg3)
        rax_2 = arg1[1];
    else
        rax_2 = 0;
    
    *(arg1[2] + 8) = rax_2;
    int64_t* rcx_1 = arg1[2];
    *rcx_1 = &rcx_1[4];
    **arg1[2] = 0;
    *(*arg1[2] + 8) = 0;
    *(*arg1[2] + 0x10) = 0;
    *(arg1[2] + 0x18) = 1;
    *(arg1[2] + 0x10) = 1;
    return arg1;
}

void** sub_140005ee0(void** arg1, char* arg2, int32_t arg3, int32_t arg4, int32_t arg5)
{
    void** arg_8 = arg1;
    int32_t var_68 = 0;
    
    if (arg5)
    {
        *arg1 = &data_140018e98;
        std::ios::ios<char, struct std::char_traits<char> >(&arg1[0x16]);
        int32_t var_68_1 = 1;
    }
    
    std::istream::istream<char, struct std::char_traits<char> >(arg1, &arg1[2], 0);
    *(*(*arg1 + 4) + arg1) = &std::ifstream::`vftable';
    int64_t rcx_3 = *(*arg1 + 4);
    *(rcx_3 + arg1 - 4) = rcx_3 - 0xb0;
    std::streambuf::streambuf<char, struct std::char_traits<char> >();
    arg1[2] = &std::filebuf::`vftable'{for `std::streambuf'};
    *(arg1 + 0x8c) = 0;
    *(arg1 + 0x81) = 0;
    std::streambuf::_Init();
    arg1[0x12] = 0;
    *(arg1 + 0x84) = data_140021940;
    arg1[0xf] = 0;
    struct _iobuf* _Stream = std::_Fiopen(arg2, arg3 | 1, arg4);
    
    if (!_Stream)
        std::ios::setstate(*(*arg1 + 4) + arg1, 2, 0);
    else
    {
        *(arg1 + 0x8c) = 1;
        *(arg1 + 0x81) = 0;
        std::streambuf::_Init();
        char** var_50 = nullptr;
        char** _Pointer = nullptr;
        int32_t* _Count = nullptr;
        _get_stream_buffer_pointers(_Stream, &var_50, &_Pointer, &_Count);
        int32_t* _Count_1 = _Count;
        char** _Pointer_1 = _Pointer;
        char** rdx_4 = var_50;
        std::streambuf::_Init(&arg1[2], rdx_4, _Pointer_1, _Count_1, rdx_4, _Pointer_1, _Count_1);
        arg1[0x12] = _Stream;
        *(arg1 + 0x84) = data_140021940;
        arg1[0xf] = 0;
        class std::locale::facet* rax_5 = sub_140005cd0(std::streambuf::getloc(&arg1[2], &var_50));
        
        if (!std::codecvt_base::always_noconv())
        {
            arg1[0xf] = rax_5;
            std::streambuf::_Init();
        }
        else
            arg1[0xf] = 0;
        
        int64_t* var_48;
        
        if (var_48)
        {
            int64_t* rax_8 = (*(*var_48 + 0x10))(var_48);
            
            if (rax_8)
            {
                int64_t r8_2 = *rax_8;
                (*r8_2)(rax_8, 1, r8_2);
            }
        }
    }
    
    return arg1;
}

int128_t* sub_1400060e0(int128_t* arg1, void** arg2)
{
    void** r14 = arg2;
    __builtin_memset(arg1, 0, 0x20);
    int64_t rsi = r14[2];
    
    if (r14[3] > 0xf)
        r14 = *r14;
    
    int64_t rdi = 0x7fffffffffffffff;
    
    if (rsi > 0x7fffffffffffffff)
    {
        sub_140010920();
        /* no return */
    }
    
    if (rsi <= 0xf)
    {
        arg1[1] = rsi;
        *(arg1 + 0x18) = 0xf;
        *arg1 = *r14;
        return arg1;
    }
    
    int64_t rax_2 = rsi | 0xf;
    void* const rax_5;
    uint64_t rax_3;
    
    if (rax_2 <= 0x7fffffffffffffff)
    {
        rdi = rax_2;
        
        if (rax_2 < 0x16)
            rdi = 0x16;
        
        if (rdi != -1)
        {
            if (rdi + 1 >= 0x1000)
            {
                rax_3 = rdi + 0x28;
                
                if (rax_3 > rdi + 1)
                    goto label_140006160;
                
                stdext::threads::_Throw_lock_error();
                /* no return */
            }
            
            rax_5 = operator new(rdi + 1);
        }
        else
            rax_5 = nullptr;
    }
    else
    {
        rax_3 = -0x7fffffffffffffd9;
    label_140006160:
        int64_t rax_4 = operator new(rax_3);
        
        if (!rax_4)
            trap(0xd);
        
        rax_5 = (rax_4 + 0x27) & 0xffffffffffffffe0;
        *(rax_5 - 8) = rax_4;
    }
    *arg1 = rax_5;
    arg1[1] = rsi;
    *(arg1 + 0x18) = rdi;
    memcpy(rax_5, r14, rsi + 1);
    return arg1;
}

struct std::exception::VTable** std::_Parallelism_resources_exhausted::_Parallelism_resources_exhausted(struct std::exception::VTable** arg1, void* arg2)
{
    *arg1 = &std::exception::`vftable';
    *(arg1 + 8) = {0};
    __std_exception_copy(arg2 + 8, &arg1[1]);
    *arg1 = &std::bad_alloc::`vftable'{for `std::exception'};
    return arg1;
}

struct std::exception::VTable** sub_140006230(struct std::exception::VTable** arg1, void* arg2)
{
    *arg1 = &std::exception::`vftable';
    *(arg1 + 8) = {0};
    __std_exception_copy(arg2 + 8, &arg1[1]);
    *arg1 = &std::bad_array_new_length::`vftable'{for `std::bad_alloc'};
    return arg1;
}

struct std::bad_alloc::std::bad_array_new_length::VTable** sub_140006270(struct std::bad_alloc::std::bad_array_new_length::VTable** arg1)
{
    arg1[2] = 0;
    arg1[1] = "bad array new length";
    *arg1 = &std::bad_array_new_length::`vftable'{for `std::bad_alloc'};
    return arg1;
}

struct std::exception::VTable** sub_1400062a0(struct std::exception::VTable** arg1, void* arg2)
{
    *arg1 = &std::exception::`vftable';
    *(arg1 + 8) = {0};
    __std_exception_copy(arg2 + 8, &arg1[1]);
    *arg1 = &std::bad_cast::`vftable'{for `std::exception'};
    return arg1;
}

struct std::exception::std::bad_cast::VTable** sub_1400062e0(struct std::exception::std::bad_cast::VTable** arg1)
{
    arg1[2] = 0;
    arg1[1] = "bad cast";
    *arg1 = &std::bad_cast::`vftable'{for `std::exception'};
    return arg1;
}

struct std::exception::VTable** sub_140006310(struct std::exception::VTable** arg1, void* arg2)
{
    *arg1 = &std::exception::`vftable';
    *(arg1 + 8) = {0};
    __std_exception_copy(arg2 + 8, &arg1[1]);
    return arg1;
}

int64_t sub_140006350(int128_t* arg1)
{
    if (*(arg1 + 0x18))
        *arg1 = {0};
    
    void* rbx = *(arg1 + 0x18);
    
    if (rbx)
    {
        void* rcx = *(rbx + 0x10);
        
        if (rcx)
        {
            int64_t rax_1 = *(rcx + 0x10);
            
            if (rax_1 <= 1)
            {
                if (!rax_1)
                    _wassert(u"shared_->refcount > 0", 
                        u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\a"
                    "llocators.h", 
                        0x116);
                
                int64_t* rdx_1 = *(rbx + 0x10);
                void* rcx_1 = *rdx_1;
                
                while (*(rcx_1 + 0x10))
                {
                    *rdx_1 = *(rcx_1 + 0x10);
                    free(rcx_1);
                    rdx_1 = *(rbx + 0x10);
                    rcx_1 = *rdx_1;
                }
                
                *(rcx_1 + 8) = 0;
                void* rcx_2 = *(rbx + 0x10);
                int64_t rsi_1 = *(rcx_2 + 8);
                
                if (*(rcx_2 + 0x18))
                    free(rcx_2);
                
                sub_140014cdc(rsi_1);
            }
            else
                *(rcx + 0x10) = rax_1 - 1;
        }
        
        sub_140014cdc(rbx);
    }
    
    free(arg1[3]);
    /* tailcall */
    return sub_140014cdc(*(arg1 + 0x28));
}

int64_t sub_140006450(void* arg1)
{
    free(*(arg1 + 0x10));
    /* tailcall */
    return sub_140014cdc(*(arg1 + 8));
}

void _guard_check_icall(void (* arg1)()) __pure
{
    return;
}

int128_t* sub_140006490(int128_t* arg1)
{
    int128_t* result = arg1[1];
    *result = *arg1;
    return result;
}

void sub_1400064a0(void* arg1)
{
    int64_t rcx_1 = *(arg1 + 8);
    
    if (!rcx_1)
        return;
    
    /* tailcall */
    return sub_140014cdc(rcx_1);
}

void sub_1400064c0(int64_t* arg1)
{
    void* rdx = *arg1;
    
    if (!rdx)
        return;
    
    void* rcx;
    
    if ((arg1[2] - rdx) >> 3 << 3 < 0x1000)
        rcx = rdx;
    else
    {
        rcx = *(rdx - 8);
        
        if (rdx - rcx - 8 > 0x1f)
            trap(0xd);
    }
    
    sub_140014cdc(rcx);
    __builtin_memset(arg1, 0, 0x18);
}

void sub_140006530(void* arg1)
{
    void* rbx = *(arg1 + 8);
    
    if (rbx)
    {
        sub_1400105c0(rbx + 0x30);
        sub_1400105c0(rbx + 0x10);
    }
    
    int64_t rcx_2 = *(arg1 + 8);
    
    if (rcx_2)
        sub_140014cdc(rcx_2);
}

int64_t sub_140006580(struct std::streambuf::std::filebuf::VTable** arg1)
{
    char* rbx = arg1;
    *arg1 = &std::filebuf::`vftable'{for `std::streambuf'};
    
    if (arg1[0x10] && std::streambuf::eback() == &rbx[0x70])
    {
        char* rdx_2 = *(rbx + 0x88);
        *(rbx + 0x90);
        std::streambuf::setg(rbx, rdx_2, rdx_2);
    }
    
    if (rbx[0x7c])
        sub_140010a60(rbx);
    
    /* tailcall */
    return std::streambuf::~streambuf<char, struct std::char_traits<char> >(rbx);
}

void j_sub_1400105c0(int64_t* arg1)
{
    /* tailcall */
    return sub_1400105c0(arg1);
}

int64_t j_sub_140010630(int64_t* arg1)
{
    /* tailcall */
    return sub_140010630(arg1);
}

int64_t sub_140006610(int64_t* arg1)
{
    int64_t* rbx = *arg1;
    *rbx[1] = 0;
    int64_t* i_1 = *rbx;
    
    if (i_1)
    {
        int64_t* i;
        
        do
        {
            i = *i_1;
            sub_1400105c0(&i_1[6]);
            sub_1400105c0(&i_1[2]);
            sub_140014cdc(i_1);
            i_1 = i;
        } while (i);
    }
    
    /* tailcall */
    return sub_140014cdc(*arg1);
}

void sub_140006690(int64_t* arg1)
{
    int64_t* rcx = *arg1;
    
    if (!rcx)
        return;
    
    /* jump -> **rcx */
}

int64_t sub_1400066b0(int64_t* arg1)
{
    void* rbx = *arg1;
    int64_t rcx = *(rbx + 0x30);
    *(rbx + 0x38) = rcx;
    free(rcx);
    __builtin_memset(rbx + 0x30, 0, 0x18);
    return 0;
}

int64_t sub_1400066e0(int64_t* arg1)
{
    void* rdx = *arg1;
    int64_t result = *(rdx + 0x10);
    *(rdx + 0x18) = result;
    return result;
}

class std::basic_streambuf<unsigned short>* sub_1400066f0(int64_t* arg1)
{
    int64_t* rdx = *arg1;
    class std::basic_streambuf<unsigned short>* result = std::ios::rdbuf(*(*rdx + 4) + rdx);
    
    if (!result)
        return result;
    
    struct std::basic_streambuf<unsigned short>::VTable* vtable = result->vtable;
    return vtable->_Unlock(result, vtable);
}

int64_t Concurrency::invalid_oversubscribe_operation::~invalid_oversubscribe_operation(struct std::exception::VTable** arg1)
{
    *arg1 = &std::exception::`vftable';
    /* tailcall */
    return __std_exception_destroy(&arg1[1]);
}

void sub_140006740(void* arg1)
{
    int64_t* rcx = *(arg1 + 8);
    
    if (!rcx)
        return;
    
    int64_t* rax = (*(*rcx + 0x10))(rcx);
    
    if (rax)
        /* jump -> **rax */
}

class std::basic_streambuf<unsigned short>* sub_140006770(int64_t* arg1)
{
    int64_t* rdx = *arg1;
    class std::basic_streambuf<unsigned short>* result = std::ios::rdbuf(*(*rdx + 4) + rdx);
    
    if (!result)
        return result;
    
    struct std::basic_streambuf<unsigned short>::VTable* vtable = result->vtable;
    return vtable->_Unlock(result, vtable);
}

int64_t sub_1400067a0(int64_t* arg1)
{
    *(*(*arg1 + 4) + &arg1[0x16] - 0xb0) = &std::ifstream::`vftable';
    int64_t rdx_1 = *(*arg1 + 4);
    *(rdx_1 + &arg1[0x16] - 0xb4) = rdx_1 - 0xb0;
    sub_140006580(&arg1[2]);
    std::istream::~istream<char, struct std::char_traits<char> >();
    /* tailcall */
    return std::ios::~ios<char, struct std::char_traits<char> >(&arg1[0x16]);
}

int64_t std::basic_istream<char,struct std::char_traits<char> >::_Add_vtordisp1`vtordisp{4294967292, 0}'(void* arg1, char arg2)
{
    /* tailcall */
    return sub_140006850(arg1 - *(arg1 - 4), arg2);
}

struct std::streambuf::std::filebuf::VTable** std::basic_filebuf<char,struct std::char_traits<char> >::`scalar deleting destructor'(struct std::streambuf::std::filebuf::VTable** arg1, char arg2)
{
    sub_140006580(arg1);
    
    if (arg2 & 1)
        sub_140014cdc(arg1);
    
    return arg1;
}

int64_t* sub_140006850(class std::basic_ios<unsigned short>* arg1, char arg2)
{
    *(*(*(arg1 - 0xb0) + 4) + arg1 - 0xb0) = &std::ifstream::`vftable';
    int64_t r8_1 = *(*(arg1 - 0xb0) + 4);
    *(r8_1 + arg1 - 0xb4) = r8_1 - 0xb0;
    sub_140006580(&arg1[-1]);
    std::istream::~istream<char, struct std::char_traits<char> >();
    std::ios::~ios<char, struct std::char_traits<char> >(arg1);
    
    if (arg2 & 1)
        sub_140014cdc(arg1 - 0xb0);
    
    return arg1 - 0xb0;
}

struct FVarDescriptor::VTable** std::_Func_impl<bool (__cdecl*)(enum Concurrency::agent_status const& __ptr64),class std::allocator<int32_t>,bool,enum std::allocator<int32_t> const& __ptr64>::`scalar deleting destructor'(struct FVarDescriptor::VTable** arg1, char arg2)
{
    *arg1 = &FVarDescriptor::`vftable';
    
    if (arg2 & 1)
        sub_140014cdc(arg1);
    
    return arg1;
}

struct std::exception::VTable** std::bad_typeid::`scalar deleting destructor'(struct std::exception::VTable** arg1, char arg2)
{
    *arg1 = &std::exception::`vftable';
    __std_exception_destroy(&arg1[1]);
    
    if (arg2 & 1)
        sub_140014cdc(arg1);
    
    return arg1;
}

uint64_t sub_140006960(int64_t* arg1, int64_t* arg2)
{
    int64_t r13;
    int64_t var_30 = r13;
    void var_a8;
    int64_t rax_1 = __security_cookie ^ &var_a8;
    int64_t* _Str1_2 = arg2;
    int64_t* _Str = arg1;
    
    if (*(data_140021000 + 0xe) != 3)
    {
        data_140021000 = {0};
        *(data_140021000 + 0xe) = 3;
    }
    
    int64_t* r15 = data_140021010;
    int64_t* var_80 = r15;
    
    if (!r15)
    {
        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
        r15 = data_140021010;
        var_80 = r15;
    }
    
    char* _Str1 = _Str1_2;
    
    if (_Str1_2[3] > 0xf)
        _Str1 = *_Str1_2;
    
    int32_t rax_2 = _stricmp(_Str1, "true");
    int32_t rax_3;
    
    if (rax_2)
    {
        int64_t* _Str1_1 = _Str1_2;
        
        if (_Str1_2[3] > 0xf)
            _Str1_1 = *_Str1_2;
        
        rax_3 = _stricmp(_Str1_1, "false");
    }
    
    char var_88;
    int64_t r14;
    
    if (!rax_2 || !rax_3)
    {
        r14 = 1;
        var_88 = 1;
    label_140006a7f:
        r13 = 0;
    }
    else
    {
        r14 = 0;
        var_88 = 0;
        int64_t* _Str1_3 = _Str1_2;
        
        if (_Str1_2[3] > 0xf)
            _Str1_3 = *_Str1_2;
        
        int32_t _C = *_Str1_3;
        int32_t rax_4;
        
        if (_C != 0x2d)
        {
            r13 = 0;
            rax_4 = isdigit(_C);
        }
        
        if (_C == 0x2d || rax_4)
        {
            r13 = 1;
            int64_t i = 1;
            
            if (_Str1_2[2] > 1)
            {
                do
                {
                    int64_t* _Str1_4;
                    
                    if (_Str1_2[3] <= 0xf)
                        _Str1_4 = _Str1_2;
                    else
                        _Str1_4 = *_Str1_2;
                    
                    if (!isdigit(*(_Str1_4 + i)))
                        goto label_140006a7f;
                    
                    i += 1;
                } while (i < _Str1_2[2]);
            }
        }
    }
    
    char* _Str_1 = _Str;
    
    if (_Str[3] > 0xf)
        _Str_1 = *_Str;
    
    if (!_Str_1)
        _wassert(u"str != 0", u".\rapidjson\include\rapidjson/document.h", 0x1a8);
    
    int32_t rax_6 = strlen(_Str_1);
    int128_t var_78 = {0};
    *(&var_78 + 0xe) = 0x405;
    *(&var_78 + 8) = (*(&var_78 + 8) & 0xffff000000000000) | _Str_1;
    var_78 = rax_6;
    
    if (*(data_140021000 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x54f);
    
    if (!(*(&var_78 + 0xe) & 0x400))
        _wassert(u"name.IsString()", u".\rapidjson\include\rapidjson/document.h", 0x550);
    
    int64_t* _Str1_7;
    sub_140001220(&data_140021000, &_Str1_7, &var_78);
    
    if (*(data_140021000 + 0xe) != 3)
        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4f7);
    
    uint64_t result;
    int64_t var_60;
    
    if (_Str1_7 == (*data_140021000 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
    {
        var_78 = {0};
        *(&var_78 + 0xe) = 0;
        uint64_t rdi_3 = _Str[2];
        
        if (_Str[3] > 0xf)
            _Str = *_Str;
        
        int64_t* _Str1_6 = &data_140018ea0;
        int64_t* _Str_2 = &data_140018ea0;
        
        if (_Str)
            _Str_2 = _Str;
        
        if (!_Str && rdi_3)
            _wassert(u"str != 0 || len == 0u", u".\rapidjson\include\rapidjson/document.h", 0x19c);
        
        char* rsi_1 = rdi_3;
        int128_t* rdi_4;
        
        if (rdi_3 > 0xd)
        {
            *(&var_78 + 0xe) = 0xc05;
            var_78 = rdi_3;
            rdi_4 = sub_14000c7a0(var_80, rdi_3 + 1);
            *(&var_78 + 8) = (*(&var_78 + 8) & 0xffff000000000000) | rdi_4;
            memcpy(rdi_4, _Str_2, rsi_1);
        }
        else
        {
            *(&var_78 + 0xe) = 0x1c05;
            *(&var_78 + 0xd) = 0xd - rdi_3;
            rdi_4 = &var_78;
            memmove(&var_78, _Str_2, rsi_1);
        }
        
        *(rsi_1 + rdi_4) = 0;
        _Str1_7 = {0};
        int16_t var_5a_1 = 0;
        
        if (var_88)
        {
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            int32_t rax_16 = _stricmp(_Str1_2, "true");
            _Str1_7 = {0};
            int16_t rax_17 = -(rax_16);
            int16_t var_5a_2 = rax_17 - rax_17 + 0xa;
        }
        else if (!r13)
        {
            uint64_t rdi_5 = _Str1_2[2];
            
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            if (_Str1_2)
                _Str1_6 = _Str1_2;
            
            if (!_Str1_2 && rdi_5)
                _wassert(u"str != 0 || len == 0u", u".\rapidjson\include\rapidjson/document.h", 
                    0x19c);
            
            char* rbx;
            
            if (rdi_5 > 0xd)
            {
                int16_t var_5a_5 = 0xc05;
                _Str1_7 = rdi_5;
                rbx = sub_14000c7a0(var_80, rdi_5 + 1);
                int64_t var_60_1 = (var_60 & 0xffff000000000000) | rbx;
                memcpy(rbx, _Str1_6, rdi_5);
            }
            else
            {
                int16_t var_5a_4 = 0x1c05;
                *(&var_60 + 5) = 0xd - rdi_5;
                rbx = &_Str1_7;
                memmove(&_Str1_7, _Str1_6, rdi_5);
            }
            
            rbx[rdi_5] = 0;
        }
        else
        {
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            int32_t _Str1_9 = atoi(_Str1_2);
            _Str1_7 = {0};
            _Str1_7 = _Str1_9;
            int16_t rcx_30 = 0xb6;
            
            if (_Str1_9 >= 0)
                rcx_30 = 0x1f6;
            
            int16_t var_5a_3 = rcx_30;
        }
        
        if (*(data_140021000 + 0xe) != 3)
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x56c);
        
        if (!(*(&var_78 + 0xe) & 0x400))
            _wassert(u"name.IsString()", u".\rapidjson\include\rapidjson/document.h", 0x56d);
        
        int32_t rcx_41 = *(data_140021000 + 4);
        int32_t rdx_9 = *data_140021000;
        int64_t rcx_37;
        
        if (rdx_9 < rcx_41)
            rcx_37 = *(data_140021000 + 8);
        else
        {
            int32_t rbx_3;
            
            if (!rcx_41)
            {
                rbx_3 = 0x10;
                rcx_41 = 0;
            label_14000705a:
                void* rax_20 =
                    sub_140004670(var_80, *(data_140021000 + 8) & 0xffffffffffff, rcx_41, rbx_3);
                rcx_37 = (*(data_140021000 + 8) & 0xffff000000000000) | rax_20;
                *(data_140021000 + 8) = rcx_37;
                *(data_140021000 + 4) = rbx_3;
                rdx_9 = *data_140021000;
            }
            else
            {
                rbx_3 = ((rcx_41 + 1) >> 1) + rcx_41;
                
                if (rbx_3 > rcx_41)
                    goto label_14000705a;
                
                rcx_37 = *(data_140021000 + 8);
            }
        }
        
        result = rdx_9 << 5;
        int64_t rcx_38 = rcx_37 & 0xffffffffffff;
        *(result + rcx_38) = var_78;
        *(result + rcx_38 + 0x10) = _Str1_7;
        *data_140021000 += 1;
    }
    else
    {
        if (_Str[3] > 0xf)
            _Str = *_Str;
        
        if (!_Str)
            _wassert(u"str != 0", u".\rapidjson\include\rapidjson/document.h", 0x1a8);
        
        int32_t rax_9 = strlen(_Str);
        var_78 = {0};
        *(&var_78 + 0xe) = 0x405;
        *(&var_78 + 8) = (*(&var_78 + 8) & 0xffff000000000000) | _Str;
        var_78 = rax_9;
        
        if (*(data_140021000 + 0xe) != 3)
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x54f);
        
        if (!(*(&var_78 + 0xe) & 0x400))
            _wassert(u"name.IsString()", u".\rapidjson\include\rapidjson/document.h", 0x550);
        
        sub_140001220(&data_140021000, &_Str1_7, &var_78);
        
        if (*(data_140021000 + 0xe) != 3)
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
        
        int64_t* _Str1_8 = _Str1_7;
        int64_t* rdi_1;
        
        if (_Str1_8 == (*data_140021000 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
        {
            _wassert(u"false", u".\rapidjson\include\rapidjson/document.h", 0x4cf);
            TEB* gsbase;
            rdi_1 = *(gsbase->ThreadLocalStoragePointer + (data_1400219b0 << 3)) + 8;
            *rdi_1 = {0};
        }
        else
            rdi_1 = &_Str1_8[2];
        
        if (r14)
        {
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            int32_t rax_13 = _stricmp(_Str1_2, "true");
            *rdi_1 = {0};
            result = -(rax_13);
            result = result - result;
            result += 0xa;
            *(rdi_1 + 0xe) = result;
        }
        else if (!r13)
        {
            int32_t rsi = _Str1_2[2];
            
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            int64_t* _Str1_5 = &data_140018ea0;
            
            if (_Str1_2)
                _Str1_5 = _Str1_2;
            
            if (!_Str1_2 && rsi)
                _wassert(u"str != 0 || len == 0u", u".\rapidjson\include\rapidjson/document.h", 
                    0x19c);
            
            _Str1_7 = _Str1_5;
            var_60 = rsi;
            result = sub_14000d8d0(rdi_1, &_Str1_7, r15);
        }
        else
        {
            if (_Str1_2[3] > 0xf)
                _Str1_2 = *_Str1_2;
            
            result = atoi(_Str1_2);
            *rdi_1 = {0};
            *rdi_1 = result;
            int16_t rcx_19 = 0xb6;
            
            if (result >= 0)
                rcx_19 = 0x1f6;
            
            *(rdi_1 + 0xe) = rcx_19;
        }
    }
    __security_check_cookie(rax_1 ^ &var_a8);
    return result;
}

uint64_t sub_140007090(char* arg1)
{
    __chkstk(0x11308);
    void var_11348;
    int64_t rax_1 = __security_cookie ^ &var_11348;
    FILE* _Stream = nullptr;
    fopen_s(&_Stream, arg1, "rb");
    FILE* _Stream_1 = _Stream;
    uint64_t result;
    
    if (_Stream_1)
    {
        FILE* _Stream_2 = _Stream_1;
        char _Buffer[0x10000];
        char (* var_112e0_1)[0x10000] = &_Buffer;
        int64_t var_112d8_1 = 0x10000;
        char var_112b0_1 = 0;
        int64_t var_112b8_1 = 0;
        int32_t result_1 = 1;
        uint64_t rax_2 = fread(&_Buffer, 1, 0x10000, _Stream_1);
        uint64_t var_112c0_1 = rax_2;
        char (* var_112c8_1)[0x10000] = var_112e0_1;
        
        if (rax_2 < var_112d8_1)
        {
            (*var_112e0_1)[rax_2] = 0;
            void* var_112d0_2 = &(*var_112e0_1)[rax_2];
            char var_112b0_2 = 1;
        }
        
        int128_t var_110b8 = {0};
        *(&var_110b8 + 0xe) = 0;
        int128_t var_110a8_1 = {0};
        int128_t var_11098_1 = {0};
        int128_t var_11088_1 = {0};
        int64_t var_11078_1 = 0;
        int64_t var_11070_1 = 0x400;
        int32_t var_11068_1 = 0;
        int64_t var_11060_1 = 0;
        int64_t* rax_3 = operator new(0x18);
        int64_t* var_112f0_1 = rax_3;
        int64_t* rax_4;
        
        if (!rax_3)
            rax_4 = nullptr;
        else
            rax_4 = sub_140005df0(rax_3, 0x10000, 0);
        
        var_110a8_1 = rax_4;
        *(&var_110a8_1 + 8) = rax_4;
        sub_140003260(&var_110b8, &_Stream_2);
        fclose(_Stream);
        
        if (!var_11068_1)
        {
            HANDLE rax_5 = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
            
            if (rax_5 != -1)
            {
                struct PROCESSENTRY32 lppe;
                lppe.dwSize = 0x130;
                HANDLE hObject = nullptr;
                HANDLE hObject_1 = nullptr;
                
                if (Process32First(rax_5, &lppe))
                {
                    BOOL i;
                    
                    do
                    {
                        var_1127c;
                        
                        if (!strcmp(&var_1127c, "Roblox.app"))
                        {
                            HANDLE hObject_2 =
                                OpenProcess(PROCESS_ALL_ACCESS, 0, lppe.th32ProcessID);
                            hObject = hObject_2;
                            hObject_1 = hObject_2;
                            break;
                        }
                        
                        i = Process32Next(rax_5, &lppe);
                    } while (i);
                }
                
                CloseHandle(rax_5);
                
                if (hObject)
                {
                    void* rax_8 = sub_1400110d0(hObject);
                    void* r14_1 = rax_8;
                    
                    if (rax_8)
                    {
                        int32_t r12_1 = 0;
                        int32_t var_11314_1 = 0;
                        int32_t rsi_1 = 0;
                        int32_t var_11318_1 = 0;
                        int128_t var_11138 = {0};
                        void* var_11128_1 = nullptr;
                        int64_t var_11120_1 = 0xf;
                        var_11138 = 0;
                        
                        if (*(&var_110b8 + 0xe) != 3)
                            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 
                                0x4fa);
                        
                        char* _Str_3 = *(&var_110b8 + 8) & 0xffffffffffff;
                        
                        while (true)
                        {
                            if (*(&var_110b8 + 0xe) != 3)
                                _wassert(u"IsObject()", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                            
                            if (_Str_3 == (var_110b8 << 5) + (*(&var_110b8 + 8) & 0xffffffffffff))
                                break;
                            
                            if (!(*(_Str_3 + 0xe) & 0x400))
                                _wassert(u"IsString()", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x73d);
                            
                            char* _Str_1;
                            
                            if (!(*(_Str_3 + 0xe) & 0x1000))
                                _Str_1 = *(_Str_3 + 8) & 0xffffffffffff;
                            else
                                _Str_1 = _Str_3;
                            
                            int128_t var_110f8;
                            __builtin_memset(&var_110f8, 0, 0x20);
                            sub_140004b90(&var_110f8, _Str_1, strlen(_Str_1));
                            int128_t var_11158 = {0};
                            int64_t var_11148_1 = 0;
                            int64_t var_11140_1 = 0xf;
                            var_11158 = 0;
                            int16_t rax_12 = *(_Str_3 + 0x1e);
                            int64_t var_110e0;
                            int64_t* var_110d8;
                            int64_t var_110c0;
                            char const* const _Str_2;
                            
                            if (rax_12 & 8)
                            {
                                _Str_2 = "false";
                                
                                if (rax_12 == 0xa)
                                    _Str_2 = "true";
                                
                            label_140007634:
                                sub_140004a20(&var_11158, _Str_2, strlen(_Str_2));
                            label_140007639:
                                char* rsi_2 = nullptr;
                                int32_t var_11310 = 0;
                                struct FVarDescriptor::FVarDescriptorBool::VTable** rax_17 =
                                    sub_1400112f0(hObject, r14_1, &var_110f8, &var_11310);
                                int128_t* r14_2 = var_110f8;
                                char* var_11328;
                                
                                if (rax_17)
                                {
                                    struct FVarDescriptor::FVarDescriptorBool::VTable* r9_1 =
                                        *rax_17;
                                    r9_1->_purecall(rax_17, hObject, &var_11158, r9_1, var_11328);
                                    /* no return */
                                }
                                
                                char* _Str = sub_1400089e0(var_11310);
                                int64_t var_110e8;
                                
                                if (0x7fffffffffffffff - var_110e8 < 2)
                                {
                                    sub_140010920();
                                    /* no return */
                                }
                                
                                int128_t* r12_2 = &var_110f8;
                                
                                if (var_110e0 > 0xf)
                                    r12_2 = r14_2;
                                
                                int128_t var_11118;
                                __builtin_memset(&var_11118, 0, 0x20);
                                int64_t rdi_6;
                                
                                if (var_110e8 + 2 <= 0xf)
                                {
                                    rdi_6 = 0xf;
                                    rsi_2 = &var_11118;
                                label_140007ad2:
                                    int64_t var_11108_1 = var_110e8 + 2;
                                    memcpy(rsi_2, r12_2, var_110e8);
                                    *(rsi_2 + var_110e8) = 0x203a;
                                    rsi_2[var_110e8 + 2] = 0;
                                    int64_t* rax_22 = sub_140004990(&var_11118, _Str, strlen(_Str));
                                    lppe.szExeFile[0x100] = 0;
                                    lppe.szExeFile[0x101] = 0;
                                    lppe.szExeFile[0x102] = 0;
                                    lppe.szExeFile[0x103] = 0;
                                    int64_t var_11168_1 = 0;
                                    int64_t var_11160_1 = 0;
                                    int128_t zmm0_2 = *rax_22;
                                    lppe.szExeFile[0x100] = zmm0_2;
                                    lppe.szExeFile[0x101] = *(&zmm0_2 + 1);
                                    lppe.szExeFile[0x102] = *(&zmm0_2 + 2);
                                    lppe.szExeFile[0x103] = *(&zmm0_2 + 3);
                                    var_11168_1 = *(rax_22 + 0x10);
                                    rax_22[2] = 0;
                                    rax_22[3] = 0xf;
                                    *rax_22 = 0;
                                    var_11178;
                                    char* rcx_36 = &var_11178;
                                    char* rax_26;
                                    
                                    if (var_11160_1 - var_11168_1 < 1)
                                    {
                                        var_11328 = 1;
                                        rax_26 =
                                            sub_140005080(rcx_36, 1, 0, &data_140019668, var_11328);
                                    }
                                    else
                                    {
                                        int64_t var_11168_2 = var_11168_1 + 1;
                                        
                                        if (var_11160_1 > 0xf)
                                        {
                                            rcx_36 = lppe.szExeFile[0x100];
                                            *(&rcx_36 + 1) = lppe.szExeFile[0x101];
                                            *(&rcx_36 + 2) = lppe.szExeFile[0x102];
                                            *(&rcx_36 + 3) = lppe.szExeFile[0x103];
                                        }
                                        
                                        rcx_36[var_11168_1] = 0xa;
                                        rcx_36[var_11168_1 + 1] = 0;
                                        rax_26 = &var_11178;
                                    }
                                    
                                    zmm0_2 = *rax_26;
                                    var_110d8 = zmm0_2;
                                    uint128_t zmm1_1 = *(rax_26 + 0x10);
                                    uint128_t var_110c8_1 = zmm1_1;
                                    *(rax_26 + 0x10) = 0;
                                    *(rax_26 + 0x18) = 0xf;
                                    *rax_26 = 0;
                                    char* r14_4 = zmm1_1;
                                    int64_t* r9_2 = &var_110d8;
                                    int64_t* rsi_4 = zmm0_2;
                                    int64_t r15_2 = _mm_bsrli_si128(zmm1_1, 8);
                                    
                                    if (r15_2 > 0xf)
                                        r9_2 = rsi_4;
                                    
                                    void* rcx_37 = var_11128_1;
                                    
                                    if (r14_4 > var_11120_1 - rcx_37)
                                    {
                                        var_11328 = r14_4;
                                        sub_140005080(&var_11138, r14_4, 0, r9_2, var_11328);
                                        r15_2 = var_110c0;
                                        rsi_4 = var_110d8;
                                    }
                                    else
                                    {
                                        var_11128_1 = rcx_37 + r14_4;
                                        int128_t* rdi_7 = &var_11138;
                                        
                                        if (var_11120_1 > 0xf)
                                            rdi_7 = var_11138;
                                        
                                        void* rdi_8 = rdi_7 + rcx_37;
                                        memmove(rdi_8, r9_2, r14_4);
                                        *(r14_4 + rdi_8) = 0;
                                    }
                                    
                                    if (r15_2 > 0xf)
                                    {
                                        if (r15_2 + 1 >= 0x1000)
                                        {
                                            int64_t* rax_30 = rsi_4[-1];
                                            
                                            if (rsi_4 - rax_30 - 8 > 0x1f)
                                                trap(0xd);
                                            
                                            rsi_4 = rax_30;
                                        }
                                        
                                        sub_140014cdc(rsi_4);
                                    }
                                    
                                    if (var_11160_1 > 0xf)
                                    {
                                        void* rcx_44;
                                        rcx_44 = lppe.szExeFile[0x100];
                                        *(&rcx_44 + 1) = lppe.szExeFile[0x101];
                                        *(&rcx_44 + 2) = lppe.szExeFile[0x102];
                                        *(&rcx_44 + 3) = lppe.szExeFile[0x103];
                                        
                                        if (var_11160_1 + 1 >= 0x1000)
                                        {
                                            void* rax_31 = *(rcx_44 - 8);
                                            
                                            if (rcx_44 - rax_31 - 8 > 0x1f)
                                                trap(0xd);
                                            
                                            rcx_44 = rax_31;
                                        }
                                        
                                        sub_140014cdc(rcx_44);
                                    }
                                    
                                    rsi_1 = var_11318_1 + 1;
                                    var_11318_1 = rsi_1;
                                    int64_t var_11168_3 = 0;
                                    int64_t var_11160_2 = 0xf;
                                    lppe.szExeFile[0x100] = 0;
                                    
                                    if (rdi_6 <= 0xf)
                                        goto label_140007d57;
                                    
                                    void* rcx_47 = var_11118;
                                    
                                    if (rdi_6 + 1 < 0x1000)
                                        goto label_140007d52;
                                    
                                    void* rax_32 = *(rcx_47 - 8);
                                    
                                    if (rcx_47 - rax_32 - 8 <= 0x1f)
                                    {
                                        rcx_47 = rax_32;
                                    label_140007d52:
                                        sub_140014cdc(rcx_47);
                                    label_140007d57:
                                        r12_1 = var_11314_1;
                                        hObject = hObject_1;
                                        int128_t* r14_5 = r14_2;
                                        
                                        if (var_11140_1 > 0xf)
                                        {
                                            void* rcx_50 = var_11158;
                                            
                                            if (var_11140_1 + 1 >= 0x1000)
                                            {
                                                void* rax_33 = *(rcx_50 - 8);
                                                
                                                if (rcx_50 - rax_33 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                rcx_50 = rax_33;
                                            }
                                            
                                            sub_140014cdc(rcx_50);
                                        }
                                        
                                        int64_t var_11148_3 = 0;
                                        int64_t var_11140_2 = 0xf;
                                        var_11158 = 0;
                                        
                                        if (var_110e0 > 0xf)
                                        {
                                            if (var_110e0 + 1 >= 0x1000)
                                            {
                                                int128_t* rax_35 = *(r14_5 - 8);
                                                
                                                if (r14_5 - rax_35 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                r14_5 = rax_35;
                                            }
                                            
                                            sub_140014cdc(r14_5);
                                        }
                                        
                                        r14_1 = rax_8;
                                        _Str_3 = &_Str_3[0x20];
                                        continue;
                                    }
                                }
                                else
                                {
                                    rdi_6 = (var_110e8 + 2) | 0xf;
                                    uint64_t rax_18;
                                    
                                    if (rdi_6 <= 0x7fffffffffffffff)
                                    {
                                        if (rdi_6 < 0x16)
                                            rdi_6 = 0x16;
                                        
                                        if (rdi_6 != -1)
                                        {
                                            if (rdi_6 + 1 >= 0x1000)
                                            {
                                                rax_18 = rdi_6 + 0x28;
                                                
                                                if (rax_18 > rdi_6 + 1)
                                                    goto label_140007a92;
                                                
                                                stdext::threads::_Throw_lock_error();
                                                /* no return */
                                            }
                                            
                                            rsi_2 = operator new(rdi_6 + 1);
                                        }
                                        
                                        var_11118 = rsi_2;
                                        goto label_140007ad2;
                                    }
                                    
                                    rdi_6 = 0x7fffffffffffffff;
                                    rax_18 = -0x7fffffffffffffd9;
                                label_140007a92:
                                    int64_t rax_19 = operator new(rax_18);
                                    
                                    if (rax_19)
                                    {
                                        rsi_2 = (rax_19 + 0x27) & 0xffffffffffffffe0;
                                        *(rsi_2 - 8) = rax_19;
                                        var_11118 = rsi_2;
                                        goto label_140007ad2;
                                    }
                                }
                            }
                            else if (!(rax_12 & 0x20))
                            {
                                if (0x400 & rax_12)
                                {
                                    _Str_2 = &_Str_3[0x10];
                                    
                                    if (!(*(_Str_2 + 0xe) & 0x400))
                                        _wassert(u"IsString()", 
                                            u".\rapidjson\include\rapidjson/document.h", 0x73d);
                                    
                                    if (!(*(_Str_2 + 0xe) & 0x1000))
                                        _Str_2 = *(_Str_2 + 8) & 0xffffffffffff;
                                    
                                    goto label_140007634;
                                }
                                
                                int64_t var_11148_4 = 0;
                                int64_t var_11140_3 = 0xf;
                                var_11158 = 0;
                                
                                if (var_110e0 <= 0xf)
                                {
                                    _Str_3 = &_Str_3[0x20];
                                    continue;
                                }
                                
                                void* rcx_54 = var_110f8;
                                
                                if (var_110e0 + 1 < 0x1000)
                                    goto label_140007e67;
                                
                                void* rax_36 = *(rcx_54 - 8);
                                
                                if (rcx_54 - rax_36 - 8 > 0x1f)
                                    trap(0xd);
                                
                                rcx_54 = rax_36;
                            label_140007e67:
                                sub_140014cdc(rcx_54);
                                _Str_3 = &_Str_3[0x20];
                                continue;
                            }
                            else
                            {
                                if (!(_Str_3[0x1e] & 0x20))
                                    _wassert(u"data_.f.flags & kIntFlag", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x719);
                                
                                char* rax_13 = sub_140012e80(&var_110d8, *(_Str_3 + 0x10));
                                
                                if (&var_11158 == rax_13)
                                    goto label_140007591;
                                
                                if (var_11140_1 <= 0xf)
                                    goto label_14000754f;
                                
                                void* rcx_19 = var_11158;
                                
                                if (var_11140_1 + 1 < 0x1000)
                                    goto label_140007548;
                                
                                void* rax_14 = *(rcx_19 - 8);
                                
                                if (rcx_19 - rax_14 - 8 <= 0x1f)
                                {
                                    rcx_19 = rax_14;
                                label_140007548:
                                    sub_140014cdc(rcx_19);
                                label_14000754f:
                                    int64_t var_11148_2 = 0;
                                    var_11140_1 = 0xf;
                                    var_11158 = 0;
                                    var_11158 = *rax_13;
                                    var_11148_2 = *(rax_13 + 0x10);
                                    *(rax_13 + 0x10) = 0;
                                    *(rax_13 + 0x18) = 0xf;
                                    *rax_13 = 0;
                                label_140007591:
                                    
                                    if (var_110c0 <= 0xf)
                                        goto label_140007639;
                                    
                                    int64_t* rcx_22 = var_110d8;
                                    
                                    if (var_110c0 + 1 < 0x1000)
                                    {
                                        sub_140014cdc(rcx_22);
                                        goto label_140007639;
                                    }
                                    
                                    int64_t* rax_15 = rcx_22[-1];
                                    
                                    if (rcx_22 - rax_15 - 8 <= 0x1f)
                                    {
                                        sub_140014cdc(rax_15);
                                        goto label_140007639;
                                    }
                                }
                            }
                            trap(0xd);
                        }
                        
                        CloseHandle(hObject);
                        char const* const rax_37 = "All flags injected successfully!";
                        
                        if (rsi_1 > 0)
                            rax_37 = "Check Davetrap console for details";
                        
                        char const* const var_11328_1 = rax_37;
                        char text[0x1000];
                        sscanf_s(&text, "Injection Complete!\n\nSucceeded: %d\nFailed: %d\n\n%s", 
                            r12_1);
                        MessageBoxA(nullptr, &text, "FastFlag Injection Results", MB_ICONASTERISK);
                        int32_t result_2;
                        result_2 = rsi_1 > 0;
                        
                        if (var_11120_1 > 0xf)
                        {
                            void* rax_38 = var_11138;
                            void* rcx_64;
                            
                            if (var_11120_1 + 1 < 0x1000)
                                rcx_64 = rax_38;
                            else
                            {
                                rcx_64 = *(rax_38 - 8);
                                
                                if (rax_38 - rcx_64 - 8 > 0x1f)
                                    trap(0xd);
                            }
                            
                            sub_140014cdc(rcx_64);
                        }
                        
                        result_1 = result_2;
                        int64_t var_11128_2 = 0;
                        int64_t var_11120_2 = 0xf;
                        var_11138 = 0;
                    }
                    else
                    {
                        CloseHandle(hObject);
                        MessageBoxA(nullptr, "Failed to find FVar container in Roblox memory", 
                            "Error", MB_ICONHAND);
                    }
                }
                else
                    MessageBoxA(nullptr, "Roblox process not found. Please start Roblox first.", 
                        "Error", MB_ICONHAND);
            }
            else
                MessageBoxA(nullptr, "Failed to create process snapshot", "Error", MB_ICONHAND);
        }
        else
            MessageBoxA(nullptr, "Failed to parse JSON file", "Error", MB_ICONHAND);
        
        sub_140006350(&var_110b8);
        result = result_1;
    }
    else
    {
        MessageBoxA(nullptr, "Failed to open JSON file", "Error", MB_ICONHAND);
        result = 1;
    }
    
    __security_check_cookie(rax_1 ^ &var_11348);
    return result;
}

int64_t sub_140007fc0(void* arg1, int32_t arg2)
{
    uint64_t rbp_1 = arg2 << 4;
    
    if (*(arg1 + 0x38) - *(arg1 + 0x30) < rbp_1)
        _wassert(u"GetSize() >= count * sizeof(T)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x8b);
    
    *(arg1 + 0x38) -= rbp_1;
    int64_t r14 = *(arg1 + 0x38);
    
    if (r14 - *(arg1 + 0x30) < 0x10)
        _wassert(u"GetSize() >= sizeof(T)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x92);
    
    void* rbx = *(arg1 + 0x38);
    
    if (!*(arg1 + 0x10))
        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
    
    int64_t* rcx = *(arg1 + 0x10);
    *(rbx - 2) = 4;
    
    if (!arg2)
        *(rbx - 8) &= 0xffff000000000000;
    else
    {
        void* rax_3 = sub_14000c7a0(rcx, rbp_1);
        *(rbx - 8) &= 0xffff000000000000;
        *(rbx - 8) |= rax_3;
        memcpy(rax_3, r14, rbp_1);
    }
    
    *(rbx - 0xc) = arg2;
    int64_t result;
    result = 1;
    *(rbx - 0x10) = arg2;
    return result;
}

int64_t sub_1400080b0(void* arg1, int32_t arg2)
{
    uint64_t rbp_1 = arg2 << 5;
    
    if (*(arg1 + 0x38) - *(arg1 + 0x30) < rbp_1)
        _wassert(u"GetSize() >= count * sizeof(T)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x8b);
    
    *(arg1 + 0x38) -= rbp_1;
    int64_t r14 = *(arg1 + 0x38);
    
    if (r14 - *(arg1 + 0x30) < 0x10)
        _wassert(u"GetSize() >= sizeof(T)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x92);
    
    void* rbx = *(arg1 + 0x38);
    
    if (!*(arg1 + 0x10))
        _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
    
    int64_t* rcx = *(arg1 + 0x10);
    *(rbx - 2) = 3;
    
    if (!arg2)
        *(rbx - 8) &= 0xffff000000000000;
    else
    {
        void* rax_3 = sub_14000c7a0(rcx, rbp_1);
        *(rbx - 8) &= 0xffff000000000000;
        *(rbx - 8) |= rax_3;
        memcpy(rax_3, r14, rbp_1);
    }
    
    *(rbx - 0xc) = arg2;
    int64_t result;
    result = 1;
    *(rbx - 0x10) = arg2;
    return result;
}

BOOL sub_1400081a0(HWND arg1)
{
    void var_288;
    int64_t rax_1 = __security_cookie ^ &var_288;
    HWND r13 = arg1;
    int32_t rsi = 1;
    int32_t var_260 = 1;
    BOOL result;
    
    if (!data_1400214b1 || *(data_140021000 + 0xe) != 3)
        result = MessageBoxA(arg1, "No flags loaded to export!", "Warning", MB_ICONEXCLAMATION);
    else
    {
        OPENFILENAMEA param0;
        param0.lStructSize = 0;
        param0.hwndOwner = 0;
        param0.hInstance = 0;
        param0.lpstrFilter = 0;
        param0.lpstrCustomFilter = 0;
        param0.nMaxCustFilter = 0;
        param0.nFilterIndex = 0;
        param0.lpstrFile = 0;
        param0.nMaxFile = 0;
        param0.lpstrFileTitle = 0;
        param0.nMaxFileTitle = 0;
        param0.lpstrInitialDir = 0;
        param0.lpstrTitle = 0;
        param0.Flags = 0;
        param0.nFileOffset = 0;
        param0.nFileExtension = 0;
        param0.lpstrDefExt = 0;
        param0.lCustData = 0;
        param0.lpfnHook = 0;
        param0.lpTemplateName = 0;
        param0.pvReserved = 0;
        param0.dwReserved = 0;
        param0.FlagsEx = 0;
        int128_t var_168;
        __builtin_strcpy(&var_168, "exported_flags.json");
        void var_154;
        memset(&var_154, 0, 0xf0);
        param0.lStructSize = 0x98;
        param0.hwndOwner = r13;
        param0.lpstrFile = &var_168;
        param0.nMaxFile = 0x104;
        param0.lpstrFilter = "JSON Files";
        param0.nFilterIndex = 1;
        param0.Flags = 0x802;
        result = GetSaveFileNameA(&param0);
        
        if (result)
        {
            char* _Str1 = strrchr(&var_168, 0x2e);
            FILE* _Stream = nullptr;
            int64_t r8_1 = fopen_s(&_Stream, &var_168, "w");
            FILE* _Stream_1 = _Stream;
            PSTR lpText;
            PSTR lpCaption;
            enum MESSAGEBOX_STYLE uType;
            
            if (!_Stream_1)
            {
                uType = MB_ICONHAND;
                lpCaption = "Error";
                lpText = "Failed to export flags!";
                arg1 = r13;
            }
            else
            {
                if (!_Str1)
                    goto label_1400086a8;
                
                int32_t rax_2;
                rax_2 = _stricmp(_Str1, ".txt");
                
                if (rax_2)
                {
                    _Stream_1 = _Stream;
                label_1400086a8:
                    int64_t r8_5 = sub_140013870(_Stream_1, "{\n", r8_1);
                    
                    if (*(data_140021000 + 0xe) != 3)
                        r8_5 = _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 
                            0x4fa);
                    
                    void* rbx_4 = *(data_140021000 + 8) & 0xffffffffffff;
                    int32_t* rdi_3 = rbx_4 + 0x10;
                    
                    while (true)
                    {
                        if (*(data_140021000 + 0xe) != 3)
                            r8_5 = _wassert(u"IsObject()", 
                                u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                        
                        if (rbx_4 == (*data_140021000 << 5)
                                + (*(data_140021000 + 8) & 0xffffffffffff))
                            break;
                        
                        if (!rsi)
                            sub_140013870(_Stream, ",\n", r8_5);
                        
                        rsi = 0;
                        
                        if (!(*(rbx_4 + 0xe) & 0x400))
                            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 
                                0x73d);
                        
                        void* r8_6;
                        
                        if (!(*(rbx_4 + 0xe) & 0x1000))
                            r8_6 = *(rbx_4 + 8) & 0xffffffffffff;
                        else
                            r8_6 = rbx_4;
                        
                        r8_5 = sub_140013870(_Stream, "  "%s": ", r8_6);
                        int16_t rax_16 = *(rbx_4 + 0x1e);
                        
                        if (0x400 & rax_16)
                        {
                            if (!(*(rdi_3 + 0xe) & 0x400))
                                _wassert(u"IsString()", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x73d);
                            
                            int32_t* r8_8;
                            
                            if (!(*(rdi_3 + 0xe) & 0x1000))
                                r8_8 = *(rdi_3 + 8) & 0xffffffffffff;
                            else
                                r8_8 = rdi_3;
                            
                            r8_5 = sub_140013870(_Stream, ""%s"", r8_8);
                            rbx_4 += 0x20;
                            rdi_3 = &rdi_3[8];
                        }
                        else if (!(rax_16 & 8))
                        {
                            if (rax_16 & 0x20)
                            {
                                if (!(*(rdi_3 + 0xe) & 0x20))
                                    _wassert(u"data_.f.flags & kIntFlag", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x719);
                                
                                r8_5 = sub_140013870(_Stream, "%d", *rdi_3);
                            }
                            
                            rbx_4 += 0x20;
                            rdi_3 = &rdi_3[8];
                        }
                        else
                        {
                            if (!(*(rdi_3 + 0xe) & 8))
                                _wassert(u"IsBool()", u".\rapidjson\include\rapidjson/document.h", 
                                    0x498);
                            
                            char const* const r8_10 = "false";
                            
                            if (*(rdi_3 + 0xe) == 0xa)
                                r8_10 = "true";
                            
                            r8_5 = sub_140013870(_Stream, "%s", r8_10);
                            rbx_4 += 0x20;
                            rdi_3 = &rdi_3[8];
                        }
                    }
                    
                    sub_140013870(_Stream, "\n}\n", r8_5);
                    r13 = arg1;
                }
                else
                {
                    if (*(data_140021000 + 0xe) != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
                    
                    char* _Str_2 = *(data_140021000 + 8) & 0xffffffffffff;
                    
                    while (true)
                    {
                        if (*(data_140021000 + 0xe) != 3)
                            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 
                                0x4fd);
                        
                        if (_Str_2 == (*data_140021000 << 5)
                                + (*(data_140021000 + 8) & 0xffffffffffff))
                            break;
                        
                        if (!(*(_Str_2 + 0xe) & 0x400))
                            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 
                                0x73d);
                        
                        char* _Str;
                        
                        if (!(*(_Str_2 + 0xe) & 0x1000))
                            _Str = *(_Str_2 + 8) & 0xffffffffffff;
                        else
                            _Str = _Str_2;
                        
                        int128_t var_1a8 = {0};
                        int64_t var_198_1 = 0;
                        int64_t var_190_1 = 0xf;
                        var_1a8 = 0;
                        int32_t rsi_1 = rsi | 1;
                        int32_t var_260_1 = rsi_1;
                        
                        if (_Str)
                        {
                            sub_1400120b0(&var_1a8, strlen(_Str));
                            
                            for (char i = *_Str; i; i = *_Str)
                            {
                                if (i != 0x22)
                                {
                                    char r9_1 = *_Str;
                                    
                                    if (r9_1 != 0x2c)
                                    {
                                        int64_t rcx_10 = var_198_1;
                                        
                                        if (rcx_10 >= var_190_1)
                                            sub_140004f10(&var_1a8, 1, 0, r9_1);
                                        else
                                        {
                                            var_198_1 = rcx_10 + 1;
                                            int128_t* rax_7 = &var_1a8;
                                            
                                            if (var_190_1 > 0xf)
                                                rax_7 = var_1a8;
                                            
                                            *(rax_7 + rcx_10) = r9_1;
                                            *(rax_7 + rcx_10 + 1) = 0;
                                        }
                                    }
                                }
                                
                                _Str = &_Str[1];
                            }
                        }
                        
                        rsi = rsi_1 & 0xfffffffe;
                        int16_t rax_8 = *(_Str_2 + 0x1e);
                        
                        if (0x400 & rax_8)
                        {
                            char* _Str_1 = &_Str_2[0x10];
                            
                            if (!(*(_Str_1 + 0xe) & 0x400))
                                _wassert(u"IsString()", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x73d);
                            
                            if (!(*(_Str_1 + 0xe) & 0x1000))
                                _Str_1 = *(_Str_1 + 8) & 0xffffffffffff;
                            
                            int128_t var_188 = {0};
                            int64_t var_178_1 = 0;
                            int64_t var_170_1 = 0xf;
                            var_188 = 0;
                            int32_t rsi_2 = rsi | 2;
                            int32_t var_260_2 = rsi_2;
                            
                            if (_Str_1)
                            {
                                sub_1400120b0(&var_188, strlen(_Str_1));
                                
                                for (char i_1 = *_Str_1; i_1; i_1 = *_Str_1)
                                {
                                    if (i_1 != 0x22)
                                    {
                                        char r9_2 = *_Str_1;
                                        
                                        if (r9_2 != 0x2c)
                                        {
                                            int64_t rcx_14 = var_178_1;
                                            
                                            if (rcx_14 >= var_170_1)
                                                sub_140004f10(&var_188, 1, 0, r9_2);
                                            else
                                            {
                                                var_178_1 = rcx_14 + 1;
                                                int128_t* rax_11 = &var_188;
                                                
                                                if (var_170_1 > 0xf)
                                                    rax_11 = var_188;
                                                
                                                *(rax_11 + rcx_14) = r9_2;
                                                *(rax_11 + rcx_14 + 1) = 0;
                                            }
                                        }
                                    }
                                    
                                    _Str_1 = &_Str_1[1];
                                }
                                
                                rsi = rsi_2 & 0xfffffffd;
                            }
                            else
                                rsi = rsi_2 & 0xfffffffd;
                            
                            int128_t* r8_2 = &var_1a8;
                            
                            if (var_190_1 > 0xf)
                                r8_2 = var_1a8;
                            
                            sub_140013870(_Stream, "%s %s\n", r8_2);
                            
                            if (var_170_1 > 0xf)
                            {
                                void* rcx_17 = var_188;
                                
                                if (var_170_1 + 1 >= 0x1000)
                                {
                                    void* rax_12 = *(rcx_17 - 8);
                                    
                                    if (rcx_17 - rax_12 - 8 > 0x1f)
                                        trap(0xd);
                                    
                                    rcx_17 = rax_12;
                                }
                                
                                sub_140014cdc(rcx_17);
                            }
                        }
                        else if (rax_8 & 8)
                        {
                            if (!(_Str_2[0x1e] & 8))
                                _wassert(u"IsBool()", u".\rapidjson\include\rapidjson/document.h", 
                                    0x498);
                            
                            *(_Str_2 + 0x1e);
                            int128_t* r8_3 = &var_1a8;
                            
                            if (var_190_1 > 0xf)
                                r8_3 = var_1a8;
                            
                            sub_140013870(_Stream, "%s %s\n", r8_3);
                        }
                        else if (rax_8 & 0x20)
                        {
                            if (!(_Str_2[0x1e] & 0x20))
                                _wassert(u"data_.f.flags & kIntFlag", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x719);
                            
                            int128_t* r8_4 = &var_1a8;
                            
                            if (var_190_1 > 0xf)
                                r8_4 = var_1a8;
                            
                            *(_Str_2 + 0x10);
                            sub_140013870(_Stream, "%s %d\n", r8_4);
                        }
                        
                        if (var_190_1 > 0xf)
                        {
                            void* rcx_22 = var_1a8;
                            
                            if (var_190_1 + 1 >= 0x1000)
                            {
                                void* rax_13 = *(rcx_22 - 8);
                                
                                if (rcx_22 - rax_13 - 8 > 0x1f)
                                    trap(0xd);
                                
                                rcx_22 = rax_13;
                            }
                            
                            sub_140014cdc(rcx_22);
                        }
                        
                        _Str_2 = &_Str_2[0x20];
                    }
                }
                
                fclose(_Stream);
                uType = MB_ICONASTERISK;
                lpCaption = "Success";
                lpText = "Flags exported successfully!";
                arg1 = r13;
            }
            
            result = MessageBoxA(arg1, lpText, lpCaption, uType);
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_288);
    return result;
}

int512_t sub_140008930(int128_t arg1 @ zmm0, int32_t arg2)
{
    int64_t rbx = arg2;
    
    if (rbx < 0xfffffecc)
        return {0};
    
    int128_t result;
    
    if (arg2 >= 0)
    {
        if (rbx > 0x134)
            _wassert(u"n >= 0 && n <= 308", 
                u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal\pow10.h", 
                0x30);
        
        result = arg1 * *(&data_140017850 + (rbx << 3));
        return result;
    }
    
    int32_t rbx_1 = -(rbx);
    
    if (rbx_1 > 0x134)
        _wassert(u"n >= 0 && n <= 308", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal\pow10.h", 
            0x30);
    
    result = arg1 / *(&data_140017850 + (rbx_1 << 3));
    return result;
}

int64_t sub_1400089e0(int32_t arg1)
{
    if (arg1 > 8)
        return "Unknown error";
    
    switch (arg1)
    {
        case 0:
        {
            return "Success";
            break;
        }
        case 1:
        {
            return "Roblox process not found";
            break;
        }
        case 2:
        {
            return "Access denied to Roblox process";
            break;
        }
        case 3:
        {
            return "FastFlag container not found in memory";
            break;
        }
        case 4:
        {
            return "Flag not found or not registered";
            break;
        }
        case 5:
        {
            return "Flag type not supported";
            break;
        }
        case 6:
        {
            return "Memory write operation failed";
            break;
        }
        case 7:
        {
            return "Flag is read-only and cannot be modified";
            break;
        }
        case 8:
        {
            return "Invalid value for flag type";
            break;
        }
    }
}

char** sub_140008a70(char** arg1)
{
    void var_2b8;
    int64_t rax_1 = __security_cookie ^ &var_2b8;
    char** var_290 = arg1;
    void var_168;
    memset(&var_168, 0, 0x104);
    GetModuleFileNameA(nullptr, &var_168, 0x104);
    int128_t var_188;
    __builtin_memset(&var_188, 0, 0x20);
    sub_140004b90(&var_188, &var_168, strlen(&var_168));
    char* var_178;
    char* r14 = var_178;
    int64_t var_170;
    int64_t r15 = var_170;
    int128_t* rdi = &var_188;
    int128_t* r12 = var_188;
    
    if (r15 > 0xf)
        rdi = r12;
    
    if (!r14)
    {
    label_140008c37:
        *arg1 = var_188;
        *(arg1 + 0x10) = var_178;
    }
    else
    {
        void* rsi_1 = -ffffffffffffffff;
        
        if (&r14[-1] < -1)
            rsi_1 = &r14[-1];
        
        char* rax_5;
        
        if (rsi_1 + 3 < 0x10)
        {
            char var_288[0xd0];
            memset(&var_288, 0, 0x100);
            
            for (char* i = &data_140018598; i != &data_14001859a; i = &i[1])
                var_288[*i] = 1;
            
            char* rax_7 = rsi_1 + rdi;
            
            while (!var_288[*rax_7])
            {
                if (rax_7 == rdi)
                    goto label_140008c37;
                
                rax_7 -= 1;
            }
            
            rax_5 = rax_7 - rdi;
        }
        else
        {
            rax_5 = j_sub_140013bc0(rdi, rsi_1 + 1, "\/", 2);
            r15 = var_170;
            r14 = var_178;
            r12 = var_188;
        }
        
        if (rax_5 == -1)
            goto label_140008c37;
        
        __builtin_memset(arg1, 0, 0x20);
        
        if (r14 < rax_5)
            rax_5 = r14;
        
        int128_t* rdx_3 = &var_188;
        
        if (r15 > 0xf)
            rdx_3 = r12;
        
        sub_140004b90(arg1, rdx_3, rax_5);
        
        if (var_170 > 0xf)
        {
            void* rax_8 = var_188;
            
            if (var_170 + 1 < 0x1000)
                sub_140014cdc(rax_8);
            else
            {
                int64_t rcx_8 = *(rax_8 - 8);
                
                if (rax_8 - rcx_8 - 8 > 0x1f)
                    trap(0xd);
                
                sub_140014cdc(rcx_8);
            }
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_2b8);
    return arg1;
}

void* sub_140008c70(void* arg1)
{
    if (!(*(arg1 + 0xe) & 0x400))
        _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
    
    if (!(*(arg1 + 0xe) & 0x1000))
        return *(arg1 + 8) & 0xffffffffffff;
    
    return arg1;
}

int64_t sub_140008cd0(HWND arg1)
{
    void var_3d8;
    int64_t rax_1 = __security_cookie ^ &var_3d8;
    int64_t result;
    
    if (!data_1400214b1 || *(data_140021000 + 0xe) != 3 || !*data_140021000)
        result = MessageBoxA(arg1, "Load a JSON file first!", "Warning", MB_ICONEXCLAMATION);
    else
    {
        sub_140011f30();
        
        if ((data_1400218b8 - data_1400218b0) & 0xfffffffffffffff8)
        {
            sub_14000c610("=== SINGLE INJECTION STARTED ===", 0);
            int32_t r15_1 = 0;
            int32_t r12_1 = 0;
            
            if (*(data_140021000 + 0xe) != 3)
                _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
            
            SendMessageA(data_140021498, 0x401, 0, *data_140021000 << 0x10);
            SendMessageA(data_140021498, 0x402, 0, 0);
            int32_t rsi_1 = 0;
            
            if (*(data_140021000 + 0xe) != 3)
                _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
            
            char* _Str_3 = *(data_140021000 + 8) & 0xffffffffffff;
            char text[0x80];
            
            while (true)
            {
                if (*(data_140021000 + 0xe) != 3)
                    _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                
                if (_Str_3 == (*data_140021000 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
                {
                    sub_140010b10();
                    SendMessageA(data_140021498, 0x402, 0, 0);
                    sscanf_s(&text, "Injection complete!\n\nSuccess: %d\nFailed: %d", r15_1);
                    sub_14000c610(&text, 0);
                    break;
                }
                
                if (!(*(_Str_3 + 0xe) & 0x400))
                    _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
                
                char* _Str;
                
                if (!(*(_Str_3 + 0xe) & 0x1000))
                    _Str = *(_Str_3 + 8) & 0xffffffffffff;
                else
                    _Str = _Str_3;
                
                int128_t var_378;
                __builtin_memset(&var_378, 0, 0x20);
                sub_140004b90(&var_378, _Str, strlen(_Str));
                int128_t var_398 = {0};
                int64_t var_388_1 = 0;
                int64_t var_380_1 = 0xf;
                var_398 = 0;
                int64_t var_368_1;
                sub_1400120b0(&var_398, var_368_1);
                int64_t rdi_2 = 0;
                int64_t var_360;
                
                if (var_368_1 > 0)
                {
                    do
                    {
                        int128_t* rax_7 = &var_378;
                        
                        if (var_360 > 0xf)
                            rax_7 = var_378;
                        
                        char r9_3 = *(rax_7 + rdi_2);
                        
                        if (r9_3 != 0x22 && r9_3 != 0x2c)
                        {
                            int64_t rcx_9 = var_388_1;
                            
                            if (rcx_9 >= var_380_1)
                                sub_140004f10(&var_398, 1, 0, r9_3);
                            else
                            {
                                var_388_1 = rcx_9 + 1;
                                int128_t* rax_9 = &var_398;
                                
                                if (var_380_1 > 0xf)
                                    rax_9 = var_398;
                                
                                *(rax_9 + rcx_9) = r9_3;
                                *(rax_9 + rcx_9 + 1) = 0;
                            }
                        }
                        
                        rdi_2 += 1;
                    } while (rdi_2 < var_368_1);
                }
                
                void* rax_10 = var_378;
                var_378 = var_398;
                var_368_1 = var_388_1;
                
                if (var_360 <= 0xf)
                    goto label_140008fe2;
                
                void* rcx_11;
                
                if (var_360 + 1 < 0x1000)
                {
                    rcx_11 = rax_10;
                label_140008fda:
                    sub_140014cdc(rcx_11);
                label_140008fe2:
                    int128_t var_3b8 = {0};
                    int64_t var_3a8_1 = 0;
                    int64_t var_3a0_1 = 0xf;
                    var_3b8 = 0;
                    int16_t rax_13 = *(_Str_3 + 0x1e);
                    void* rax_23;
                    void* rcx_17;
                    int64_t rdx_30;
                    
                    if (!(0x400 & rax_13))
                    {
                        if (rax_13 & 8)
                        {
                            if (!(_Str_3[0x1e] & 8))
                                _wassert(u"IsBool()", u".\rapidjson\include\rapidjson/document.h", 
                                    0x498);
                            
                            char const* const _Str_2 = "false";
                            
                            if (*(_Str_3 + 0x1e) == 0xa)
                                _Str_2 = "true";
                            
                            sub_140004a20(&var_3b8, _Str_2, strlen(_Str_2));
                            goto label_1400092b9;
                        }
                        
                        if (rax_13 & 0x20)
                        {
                            if (!(_Str_3[0x1e] & 0x20))
                                _wassert(u"data_.f.flags & kIntFlag", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x719);
                            
                            char* rax_21 = sub_140012e80(&var_398, *(_Str_3 + 0x10));
                            
                            if (&var_3b8 != rax_21)
                            {
                                if (var_3a0_1 > 0xf)
                                {
                                    void* rcx_21 = var_3b8;
                                    
                                    if (var_3a0_1 + 1 >= 0x1000)
                                    {
                                        void* rax_22 = *(rcx_21 - 8);
                                        
                                        if (rcx_21 - rax_22 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_21 = rax_22;
                                    }
                                    
                                    sub_140014cdc(rcx_21);
                                }
                                
                                int64_t var_3a8_2 = 0;
                                var_3a0_1 = 0xf;
                                var_3b8 = 0;
                                var_3b8 = *rax_21;
                                var_3a8_2 = *(rax_21 + 0x10);
                                *(rax_21 + 0x10) = 0;
                                *(rax_21 + 0x18) = 0xf;
                                *rax_21 = 0;
                            }
                            
                            if (var_380_1 <= 0xf)
                                goto label_1400092b9;
                            
                            rcx_17 = var_398;
                            
                            if (var_380_1 + 1 < 0x1000)
                                goto label_14000929c;
                            
                            rax_23 = *(rcx_17 - 8);
                            
                            if (rcx_17 - rax_23 - 8 > 0x1f)
                                trap(0xd);
                            
                            goto label_140009299;
                        }
                        
                        int64_t var_3a8_4 = 0;
                        int64_t var_3a0_3 = 0xf;
                        var_3b8 = 0;
                        rdx_30 = var_360;
                        
                        if (rdx_30 <= 0xf)
                        {
                            _Str_3 = &_Str_3[0x20];
                            continue;
                        }
                        else
                        {
                        label_140009414:
                            void* rcx_39 = var_378;
                            
                            if (rdx_30 + 1 >= 0x1000)
                            {
                                void* rax_28 = *(rcx_39 - 8);
                                
                                if (rcx_39 - rax_28 - 8 > 0x1f)
                                    trap(0xd);
                                
                                rcx_39 = rax_28;
                            }
                            
                            sub_140014cdc(rcx_39);
                            _Str_3 = &_Str_3[0x20];
                            continue;
                        }
                    }
                    else
                    {
                        char* _Str_1 = &_Str_3[0x10];
                        
                        if (!(*(_Str_1 + 0xe) & 0x400))
                            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 
                                0x73d);
                        
                        if (!(*(_Str_1 + 0xe) & 0x1000))
                            _Str_1 = *(_Str_1 + 8) & 0xffffffffffff;
                        
                        sub_140004a20(&var_3b8, _Str_1, strlen(_Str_1));
                        var_398 = {0};
                        int64_t var_388_2 = 0;
                        var_380_1 = 0xf;
                        var_398 = 0;
                        sub_1400120b0(&var_398, var_3a8_1);
                        int64_t rdi_4 = 0;
                        
                        if (var_3a8_1 > 0)
                        {
                            do
                            {
                                int128_t* rax_15 = &var_3b8;
                                
                                if (var_3a0_1 > 0xf)
                                    rax_15 = var_3b8;
                                
                                char r9_4 = *(rax_15 + rdi_4);
                                
                                if (r9_4 != 0x22 && r9_4 != 0x2c)
                                {
                                    int64_t rcx_15 = var_388_2;
                                    
                                    if (rcx_15 >= var_380_1)
                                        sub_140004f10(&var_398, 1, 0, r9_4);
                                    else
                                    {
                                        var_388_2 = rcx_15 + 1;
                                        int128_t* rax_17 = &var_398;
                                        
                                        if (var_380_1 > 0xf)
                                            rax_17 = var_398;
                                        
                                        *(rax_17 + rcx_15) = r9_4;
                                        *(rax_17 + rcx_15 + 1) = 0;
                                    }
                                }
                                
                                rdi_4 += 1;
                            } while (rdi_4 < var_3a8_1);
                        }
                        
                        rax_23 = var_3b8;
                        var_3b8 = var_398;
                        var_3a8_1 = var_388_2;
                        
                        if (var_3a0_1 <= 0xf)
                            goto label_1400092b9;
                        
                        if (var_3a0_1 + 1 >= 0x1000)
                        {
                            rcx_17 = *(rax_23 - 8);
                            
                            if (rax_23 - rcx_17 - 8 > 0x1f)
                                trap(0xd);
                            
                            goto label_14000929c;
                        }
                        
                    label_140009299:
                        rcx_17 = rax_23;
                    label_14000929c:
                        sub_140014cdc(rcx_17);
                    label_1400092b9:
                        int32_t rax_25 = sub_140012b20(sub_140010b70(&var_398, &var_378), &var_3b8);
                        
                        if (var_380_1 > 0xf)
                        {
                            void* rcx_28 = var_398;
                            
                            if (var_380_1 + 1 >= 0x1000)
                            {
                                void* r8_4 = *(rcx_28 - 8);
                                
                                if (rcx_28 - r8_4 - 8 > 0x1f)
                                    trap(0xd);
                                
                                rcx_28 = r8_4;
                            }
                            
                            sub_140014cdc(rcx_28);
                        }
                        
                        char var_258[0x200];
                        char rdx_26;
                        
                        if (rax_25)
                        {
                            r12_1 += 1;
                            sub_1400089e0(rax_25);
                            int128_t* r8_6 = &var_378;
                            
                            if (var_360 > 0xf)
                                r8_6 = var_378;
                            
                            sscanf_s(&var_258, "[-] %s: %s", r8_6);
                            rdx_26 = 1;
                        }
                        else
                        {
                            r15_1 += 1;
                            int128_t* r8_5 = &var_378;
                            
                            if (var_360 > 0xf)
                                r8_5 = var_378;
                            
                            sscanf_s(&var_258, "[+] %s = %s", r8_5);
                            rdx_26 = 0;
                        }
                        
                        sub_14000c610(&var_258, rdx_26);
                        rsi_1 += 1;
                        SendMessageA(data_140021498, 0x402, rsi_1, 0);
                        
                        if (var_3a0_1 <= 0xf)
                            goto label_1400093cc;
                        
                        void* rcx_36 = var_3b8;
                        
                        if (var_3a0_1 + 1 < 0x1000)
                            goto label_1400093c7;
                        
                        void* rax_27 = *(rcx_36 - 8);
                        
                        if (rcx_36 - rax_27 - 8 <= 0x1f)
                        {
                            rcx_36 = rax_27;
                        label_1400093c7:
                            sub_140014cdc(rcx_36);
                        label_1400093cc:
                            int64_t var_3a8_3 = 0;
                            int64_t var_3a0_2 = 0xf;
                            var_3b8 = 0;
                            rdx_30 = var_360;
                            
                            if (rdx_30 > 0xf)
                                goto label_140009414;
                            
                            _Str_3 = &_Str_3[0x20];
                            continue;
                        }
                    }
                }
                else
                {
                    rcx_11 = *(rax_10 - 8);
                    
                    if (rax_10 - rcx_11 - 8 <= 0x1f)
                        goto label_140008fda;
                }
                trap(0xd);
            }
            
            result = MessageBoxA(arg1, &text, "Injection Complete", MB_ICONASTERISK);
        }
        else
        {
            MessageBoxA(arg1, "No Roblox process found!\nMake sure Roblox is running.", "Error", 
                MB_ICONHAND);
            result = sub_140010b10();
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_3d8);
    return result;
}

int64_t sub_140009500()
{
    void var_518;
    int64_t rax_1 = __security_cookie ^ &var_518;
    int32_t r13 = 0;
    int32_t var_4e8 = 0;
    int32_t rdi = 0;
    int32_t var_4e8_1 = 0;
    
    if (data_1400214b0)
    {
        while (true)
        {
            if (!data_1400214b1 || *(data_140021000 + 0xe) != 3)
            {
                SetWindowTextA(data_140021478, "Error: No valid JSON loaded");
                Sleep(0x3e8);
            }
            else
            {
                sub_140011f30();
                
                if ((data_1400218b8 - data_1400218b0) >> 3)
                {
                    var_4e8_1 = rdi + 1;
                    char string[0x40];
                    sscanf_s(&string, "[Iteration %d] Found %d Roblox process(es)", rdi + 1);
                    SetWindowTextA(data_140021478, &string);
                    sub_14000c610(&string, 0);
                    int32_t r15_1 = 0;
                    int32_t r12_1 = 0;
                    
                    if (*(data_140021000 + 0xe) != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
                    
                    SendMessageA(data_140021498, 0x401, 0, *data_140021000 << 0x10);
                    SendMessageA(data_140021498, 0x402, 0, 0);
                    int32_t r14_1 = 0;
                    
                    if (*(data_140021000 + 0xe) != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
                    
                    char* _Str_3 = *(data_140021000 + 8) & 0xffffffffffff;
                    
                    while (true)
                    {
                        if (*(data_140021000 + 0xe) != 3)
                            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 
                                0x4fd);
                        
                        if (_Str_3
                            == (*data_140021000 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
                        {
                            int32_t var_4f8_1 = r12_1;
                            sscanf_s(&string, "[%d] Injected: %d success, %d failed", var_4e8_1);
                            SetWindowTextA(data_140021478, &string);
                            sub_14000c610(&string, 0);
                            break;
                        }
                        
                        if (!(*(_Str_3 + 0xe) & 0x400))
                            _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 
                                0x73d);
                        
                        char* _Str;
                        
                        if (!(*(_Str_3 + 0xe) & 0x1000))
                            _Str = *(_Str_3 + 8) & 0xffffffffffff;
                        else
                            _Str = _Str_3;
                        
                        int128_t var_4a0;
                        __builtin_memset(&var_4a0, 0, 0x20);
                        sub_140004b90(&var_4a0, _Str, strlen(_Str));
                        int128_t var_4e0 = {0};
                        int64_t var_4d0 = 0;
                        int64_t rdi_3 = 0xf;
                        int64_t var_4c8_1 = 0xf;
                        var_4e0 = 0;
                        int64_t var_490_1;
                        
                        if (var_490_1 >= 0x10)
                        {
                            if (var_490_1 > 0x7fffffffffffffff)
                            {
                                sub_140010920();
                                /* no return */
                            }
                            
                            rdi_3 = var_490_1 | 0xf;
                            char* rax_6;
                            uint64_t rax_5;
                            
                            if (rdi_3 <= 0x7fffffffffffffff)
                            {
                                if (rdi_3 < 0x16)
                                    rdi_3 = 0x16;
                                
                                if (rdi_3 != -1)
                                {
                                    if (rdi_3 + 1 >= 0x1000)
                                    {
                                        rax_5 = rdi_3 + 0x28;
                                        
                                        if (rax_5 > rdi_3 + 1)
                                            goto label_1400097a8;
                                        
                                        stdext::threads::_Throw_lock_error();
                                        /* no return */
                                    }
                                    
                                    rax_6 = operator new(rdi_3 + 1);
                                }
                                else
                                    rax_6 = nullptr;
                            }
                            else
                            {
                                rdi_3 = 0x7fffffffffffffff;
                                rax_5 = -0x7fffffffffffffd9;
                            label_1400097a8:
                                int64_t rax_7 = operator new(rax_5);
                                
                                if (!rax_7)
                                    trap(0xd);
                                
                                rax_6 = (rax_7 + 0x27) & 0xffffffffffffffe0;
                                *(rax_6 - 8) = rax_7;
                            }
                            var_4c8_1 = rdi_3;
                            *rax_6 = 0;
                            var_4e0 = rax_6;
                            var_4d0 = 0;
                        }
                        
                        int64_t rsi_2 = 0;
                        int64_t var_488;
                        
                        if (var_490_1 > 0)
                        {
                            do
                            {
                                int128_t* rax_9 = &var_4a0;
                                
                                if (var_488 > 0xf)
                                    rax_9 = var_4a0;
                                
                                char r9_6 = *(rax_9 + rsi_2);
                                
                                if (r9_6 != 0x22 && r9_6 != 0x2c)
                                {
                                    int64_t rcx_14 = var_4d0;
                                    
                                    if (rcx_14 >= rdi_3)
                                        sub_140004f10(&var_4e0, 1, 0, r9_6);
                                    else
                                    {
                                        var_4d0 = rcx_14 + 1;
                                        int128_t* rax_11 = &var_4e0;
                                        
                                        if (rdi_3 > 0xf)
                                            rax_11 = var_4e0;
                                        
                                        *(rax_11 + rcx_14) = r9_6;
                                        *(rax_11 + rcx_14 + 1) = 0;
                                    }
                                    
                                    rdi_3 = var_4c8_1;
                                }
                                
                                rsi_2 += 1;
                            } while (rsi_2 < var_490_1);
                        }
                        
                        void* rax_12 = var_4a0;
                        var_4a0 = var_4e0;
                        var_490_1 = var_4d0;
                        
                        if (var_488 <= 0xf)
                            goto label_1400098b3;
                        
                        void* rcx_16;
                        
                        if (var_488 + 1 < 0x1000)
                        {
                            rcx_16 = rax_12;
                        label_1400098ab:
                            sub_140014cdc(rcx_16);
                        label_1400098b3:
                            int128_t var_4c0 = {0};
                            int64_t var_4b0_1 = 0;
                            int64_t var_4a8_1 = 0xf;
                            var_4c0 = 0;
                            int16_t rax_15 = *(_Str_3 + 0x1e);
                            
                            if (0x400 & rax_15)
                            {
                                char* _Str_1 = &_Str_3[0x10];
                                
                                if (!(*(_Str_1 + 0xe) & 0x400))
                                    _wassert(u"IsString()", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x73d);
                                
                                if (!(*(_Str_1 + 0xe) & 0x1000))
                                    _Str_1 = *(_Str_1 + 8) & 0xffffffffffff;
                                
                                sub_140004a20(&var_4c0, _Str_1, strlen(_Str_1));
                                var_4e0 = {0};
                                var_4d0 = 0;
                                int64_t rdi_6 = 0xf;
                                int64_t var_4c8_2 = 0xf;
                                var_4e0 = 0;
                                
                                if (var_4b0_1 >= 0x10)
                                {
                                    if (var_4b0_1 > 0x7fffffffffffffff)
                                    {
                                        sub_140010920();
                                        /* no return */
                                    }
                                    
                                    rdi_6 = var_4b0_1 | 0xf;
                                    char* rax_18;
                                    uint64_t rax_17;
                                    
                                    if (rdi_6 <= 0x7fffffffffffffff)
                                    {
                                        if (rdi_6 < 0x16)
                                            rdi_6 = 0x16;
                                        
                                        if (rdi_6 != -1)
                                        {
                                            if (rdi_6 + 1 >= 0x1000)
                                            {
                                                rax_17 = rdi_6 + 0x28;
                                                
                                                if (rax_17 > rdi_6 + 1)
                                                    goto label_1400099c3;
                                                
                                                stdext::threads::_Throw_lock_error();
                                                /* no return */
                                            }
                                            
                                            rax_18 = operator new(rdi_6 + 1);
                                        }
                                        else
                                            rax_18 = nullptr;
                                    }
                                    else
                                    {
                                        rdi_6 = 0x7fffffffffffffff;
                                        rax_17 = -0x7fffffffffffffd9;
                                    label_1400099c3:
                                        int64_t rax_19 = operator new(rax_17);
                                        
                                        if (!rax_19)
                                            trap(0xd);
                                        
                                        rax_18 = (rax_19 + 0x27) & 0xffffffffffffffe0;
                                        *(rax_18 - 8) = rax_19;
                                    }
                                    var_4c8_2 = rdi_6;
                                    *rax_18 = 0;
                                    var_4e0 = rax_18;
                                    var_4d0 = 0;
                                }
                                
                                int64_t rsi_4 = 0;
                                
                                if (var_4b0_1 > 0)
                                {
                                    do
                                    {
                                        int128_t* rax_21 = &var_4c0;
                                        
                                        if (var_4a8_1 > 0xf)
                                            rax_21 = var_4c0;
                                        
                                        char r9_7 = *(rax_21 + rsi_4);
                                        
                                        if (r9_7 != 0x22 && r9_7 != 0x2c)
                                        {
                                            int64_t rcx_22 = var_4d0;
                                            
                                            if (rcx_22 >= rdi_6)
                                                sub_140004f10(&var_4e0, 1, 0, r9_7);
                                            else
                                            {
                                                var_4d0 = rcx_22 + 1;
                                                int128_t* rax_23 = &var_4e0;
                                                
                                                if (rdi_6 > 0xf)
                                                    rax_23 = var_4e0;
                                                
                                                *(rax_23 + rcx_22) = r9_7;
                                                *(rax_23 + rcx_22 + 1) = 0;
                                            }
                                            
                                            rdi_6 = var_4c8_2;
                                        }
                                        
                                        rsi_4 += 1;
                                    } while (rsi_4 < var_4b0_1);
                                }
                                
                                void* rax_24 = var_4c0;
                                var_4c0 = var_4e0;
                                var_4b0_1 = var_4d0;
                                
                                if (var_4a8_1 <= 0xf)
                                    goto label_140009aed;
                                
                                void* rcx_24;
                                
                                if (var_4a8_1 + 1 < 0x1000)
                                    rcx_24 = rax_24;
                                else
                                {
                                    rcx_24 = *(rax_24 - 8);
                                    
                                    if (rax_24 - rcx_24 - 8 > 0x1f)
                                        trap(0xd);
                                }
                                
                                sub_140014cdc(rcx_24);
                                goto label_140009aed;
                            }
                            
                            if (rax_15 & 8)
                            {
                                if (!(_Str_3[0x1e] & 8))
                                    _wassert(u"IsBool()", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x498);
                                
                                char const* const _Str_2 = "false";
                                
                                if (*(_Str_3 + 0x1e) == 0xa)
                                    _Str_2 = "true";
                                
                                sub_140004a20(&var_4c0, _Str_2, strlen(_Str_2));
                                goto label_140009aed;
                            }
                            
                            bool cond:3_1;
                            
                            if (!(rax_15 & 0x20))
                            {
                                int64_t var_4b0_3 = 0;
                                int64_t var_4a8_3 = 0xf;
                                var_4c0 = 0;
                                
                                if (var_488 <= 0xf)
                                {
                                    _Str_3 = &_Str_3[0x20];
                                    continue;
                                }
                                else
                                {
                                    cond:3_1 = var_488 + 1 < 0x1000;
                                label_140009dc6:
                                    void* rcx_46 = var_4a0;
                                    
                                    if (!cond:3_1)
                                    {
                                        void* rax_35 = *(rcx_46 - 8);
                                        
                                        if (rcx_46 - rax_35 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_46 = rax_35;
                                    }
                                    
                                    sub_140014cdc(rcx_46);
                                    _Str_3 = &_Str_3[0x20];
                                    continue;
                                }
                            }
                            else
                            {
                                if (!(_Str_3[0x1e] & 0x20))
                                    _wassert(u"data_.f.flags & kIntFlag", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x719);
                                
                                uint32_t i_4 = *(_Str_3 + 0x10);
                                char* r10_1 = (&var_4d0 + 5);
                                
                                if (i_4 >= 0)
                                {
                                    uint32_t i;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i = i_4 / 0xa;
                                        i_4 -= i * 0xa;
                                        i_4 += 0x30;
                                        *r10_1 = i_4;
                                        i_4 = i;
                                    } while (i);
                                }
                                else
                                {
                                    int32_t i_3 = -(i_4);
                                    int32_t i_1;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i_1 = i_3 / 0xa;
                                        i_3 -= i_1 * 0xa;
                                        i_3 += 0x30;
                                        *r10_1 = i_3;
                                        i_3 = i_1;
                                    } while (i_1);
                                    r10_1 -= 1;
                                    *r10_1 = 0x2d;
                                }
                                
                                char* var_480;
                                sub_1400010f0(&var_480, r10_1, (&var_4d0 + 5));
                                
                                if (var_4a8_1 > 0xf)
                                {
                                    void* rcx_34 = var_4c0;
                                    
                                    if (var_4a8_1 + 1 >= 0x1000)
                                    {
                                        void* rax_32 = *(rcx_34 - 8);
                                        
                                        if (rcx_34 - rax_32 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_34 = rax_32;
                                    }
                                    
                                    sub_140014cdc(rcx_34);
                                }
                                
                                r13 |= 3;
                                var_4c0 = var_480;
                                int128_t var_470;
                                var_4b0_1 = var_470;
                            label_140009aed:
                                int32_t rax_28 =
                                    sub_140012b20(sub_140010b70(&var_480, &var_4a0), &var_4c0);
                                int64_t var_468;
                                
                                if (var_468 > 0xf)
                                {
                                    char* rcx_27 = var_480;
                                    
                                    if (var_468 + 1 >= 0x1000)
                                    {
                                        char* r8_4 = *(rcx_27 - 8);
                                        
                                        if (rcx_27 - r8_4 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_27 = r8_4;
                                    }
                                    
                                    sub_140014cdc(rcx_27);
                                }
                                
                                char var_258[0x200];
                                char rdx_15;
                                
                                if (rax_28)
                                {
                                    r12_1 += 1;
                                    sub_1400089e0(rax_28);
                                    int128_t* r8_10 = &var_4a0;
                                    
                                    if (var_488 > 0xf)
                                        r8_10 = var_4a0;
                                    
                                    sscanf_s(&var_258, &data_140019108, r8_10);
                                    rdx_15 = 1;
                                }
                                else
                                {
                                    r15_1 += 1;
                                    int128_t* r8_5 = &var_4a0;
                                    
                                    if (var_488 > 0xf)
                                        r8_5 = var_4a0;
                                    
                                    sscanf_s(&var_258, "[+] %s = %s", r8_5);
                                    rdx_15 = 0;
                                }
                                
                                sub_14000c610(&var_258, rdx_15);
                                r14_1 += 1;
                                SendMessageA(data_140021498, 0x402, r14_1, 0);
                                
                                if (var_4a8_1 <= 0xf)
                                    goto label_140009d7a;
                                
                                void* rcx_41 = var_4c0;
                                
                                if (var_4a8_1 + 1 < 0x1000)
                                    goto label_140009d75;
                                
                                void* rax_34 = *(rcx_41 - 8);
                                
                                if (rcx_41 - rax_34 - 8 <= 0x1f)
                                {
                                    rcx_41 = rax_34;
                                label_140009d75:
                                    sub_140014cdc(rcx_41);
                                label_140009d7a:
                                    int64_t var_4b0_2 = 0;
                                    int64_t var_4a8_2 = 0xf;
                                    var_4c0 = 0;
                                    
                                    if (var_488 > 0xf)
                                    {
                                        cond:3_1 = var_488 + 1 < 0x1000;
                                        goto label_140009dc6;
                                    }
                                    
                                    _Str_3 = &_Str_3[0x20];
                                    continue;
                                }
                            }
                        }
                        else
                        {
                            rcx_16 = *(rax_12 - 8);
                            
                            if (rax_12 - rcx_16 - 8 <= 0x1f)
                                goto label_1400098ab;
                        }
                        trap(0xd);
                    }
                    
                    sub_14000c610(&data_140019140, 0);
                }
                else if (rdi)
                {
                    if (rdi == rdi / 5 * 5)
                        sub_14000c610("Still waiting for Roblox process...", 0);
                }
                else
                {
                    SetWindowTextA(data_140021478, &data_140019150);
                    sub_14000c610(&data_1400191a0, 0);
                    sub_14000c610(
                        "   Tip: Start Roblox and join a game, then the injector will detect it", 
                        0);
                }
                
                int64_t rdi_9 = data_1400218b8;
                
                for (int64_t* i_2 = data_1400218b0; i_2 != rdi_9; i_2 = &i_2[1])
                    CloseHandle(*i_2);
                
                int64_t rax_38 = data_1400218b0;
                
                if (rax_38 != data_1400218b8)
                    data_1400218b8 = rax_38;
                
                SendMessageA(data_140021498, 0x402, 0, 0);
                Sleep(0xd05);
                rdi = var_4e8_1;
            }
            
            if (!data_1400214b0)
                break;
        }
    }
    
    SetWindowTextA(data_140021478, "Stopped");
    sub_14000c610("Injection stopped", 0);
    __security_check_cookie(rax_1 ^ &var_518);
    return 0;
}

int128_t* sub_140009fb0(void* arg1, int64_t arg2)
{
    int128_t* result = sub_140004550(arg1 + 0x20, 1);
    *result = {0};
    *result = arg2;
    *(result + 0xe) = 0x96;
    
    if (arg2 >= 0)
    {
        int16_t rcx_1 = 0x196;
        *(result + 0xe) = 0x196;
        
        if (!(-0x100000000 & arg2))
        {
            rcx_1 = 0x1d6;
            *(result + 0xe) = 0x1d6;
        }
        
        if (!(arg2 & 0xffffffff80000000))
        {
            *(result + 0xe) = rcx_1 | 0x20;
            result = 1;
            return result;
        }
    }
    else if (arg2 >= -0x80000000)
        *(result + 0xe) = 0xb6;
    
    result = 1;
    return result;
}

int64_t* sub_14000a030(void* arg1, int32_t arg2)
{
    int64_t rbx = arg2;
    int64_t* result = sub_140004550(arg1 + 0x20, 1);
    int16_t rcx_1 = 0xb6;
    
    if (rbx >= 0)
        rcx_1 = 0x1f6;
    
    *result = {0};
    *(result + 0xe) = rcx_1;
    *result = rbx;
    result = 1;
    return result;
}

int64_t sub_14000a070()
{
    void var_1d8;
    int64_t rax_1 = __security_cookie ^ &var_1d8;
    char* rsi = nullptr;
    sub_140010980(&data_1400218d0);
    char* var_118;
    sub_140008a70(&var_118);
    char const* const var_198 = "all fflags.json";
    char const* const var_190 = "all flags.json";
    char const* const var_188 = "fastflags_defaults.json";
    char const* const var_180 = "defaults.json";
    FILE* _Stream_1 = nullptr;
    FILE* _Stream = nullptr;
    int32_t r12 = 0;
    int64_t result_1;
    
    while (true)
    {
        int128_t var_178;
        int64_t var_128;
        
        if (!_Stream_1)
        {
            int64_t var_108;
            
            if (0x7fffffffffffffff - var_108 < 1)
            {
                sub_140010920();
                /* no return */
            }
            
            char* r15_1 = &var_118;
            
            if (result_1 > 0xf)
                r15_1 = var_118;
            
            __builtin_memset(&var_178, 0, 0x20);
            int64_t rdi_2;
            
            if (var_108 + 1 <= 0xf)
            {
                rdi_2 = 0xf;
                rsi = &var_178;
            }
            else
            {
                rdi_2 = (var_108 + 1) | 0xf;
                uint64_t rax_3;
                
                if (rdi_2 <= 0x7fffffffffffffff)
                {
                    if (rdi_2 < 0x16)
                        rdi_2 = 0x16;
                    
                    if (rdi_2 == -1)
                        var_178 = rsi;
                    else
                    {
                        if (rdi_2 + 1 >= 0x1000)
                        {
                            rax_3 = rdi_2 + 0x28;
                            
                            if (rax_3 > rdi_2 + 1)
                                goto label_14000a19c;
                            
                            stdext::threads::_Throw_lock_error();
                            /* no return */
                        }
                        
                        rsi = operator new(rdi_2 + 1);
                        var_178 = rsi;
                    }
                }
                else
                {
                    rdi_2 = 0x7fffffffffffffff;
                    rax_3 = -0x7fffffffffffffd9;
                label_14000a19c:
                    int64_t rax_4 = operator new(rax_3);
                    
                    if (!rax_4)
                        trap(0xd);
                    
                    rsi = (rax_4 + 0x27) & 0xffffffffffffffe0;
                    *(rsi - 8) = rax_4;
                    var_178 = rsi;
                }
            }
            
            char* _Str = (&var_198)[r12];
            int64_t var_168_1 = var_108 + 1;
            memcpy(rsi, r15_1, var_108);
            rsi[var_108] = 0x5c;
            rsi[var_108 + 1] = 0;
            int64_t* rax_8 = sub_140004990(&var_178, _Str, strlen(_Str));
            int128_t var_138;
            __builtin_memset(&var_138, 0, 0x20);
            rsi = nullptr;
            var_138 = *rax_8;
            var_128 = *(rax_8 + 0x10);
            rax_8[2] = 0;
            rax_8[3] = 0xf;
            *rax_8 = 0;
            
            if (rdi_2 > 0xf)
            {
                void* rcx_6 = var_178;
                
                if (rdi_2 + 1 >= 0x1000)
                {
                    void* rax_9 = *(rcx_6 - 8);
                    
                    if (rcx_6 - rax_9 - 8 > 0x1f)
                        trap(0xd);
                    
                    rcx_6 = rax_9;
                }
                
                sub_140014cdc(rcx_6);
            }
            
            int128_t* _FileName = &var_138;
            int64_t var_120;
            
            if (var_120 > 0xf)
                _FileName = var_138;
            
            fopen_s(&_Stream, _FileName, "r");
            
            if (var_120 > 0xf)
            {
                void* rcx_10 = var_138;
                
                if (var_120 + 1 >= 0x1000)
                {
                    void* rax_10 = *(rcx_10 - 8);
                    
                    if (rcx_10 - rax_10 - 8 > 0x1f)
                        trap(0xd);
                    
                    rcx_10 = rax_10;
                }
                
                sub_140014cdc(rcx_10);
            }
            
            r12 += 1;
            _Stream_1 = _Stream;
            
            if (r12 < 2)
                continue;
            else if (!_Stream_1)
                break;
        }
        
        fseek(_Stream_1, 0, 2);
        int32_t rax_11 = ftell(_Stream);
        fseek(_Stream, 0, 0);
        int64_t* _Buffer = malloc(rax_11 + 1);
        *(fread(_Buffer, 1, rax_11, _Stream) + _Buffer) = 0;
        fclose(_Stream);
        int128_t zmm0_1 = {0};
        int128_t var_b8 = zmm0_1;
        *(&var_b8 + 0xe) = 0;
        int128_t var_a8_1 = zmm0_1;
        int128_t var_98_1 = {0};
        int128_t var_88_1 = zmm0_1;
        int64_t var_78_1 = 0;
        int64_t var_70_1 = 0x400;
        int32_t var_68_1 = 0;
        int64_t var_60_1 = 0;
        int64_t* _Buffer_3 = operator new(0x18);
        int64_t* _Buffer_1 = _Buffer_3;
        int64_t* rax_13;
        
        if (!_Buffer_3)
            rax_13 = nullptr;
        else
            rax_13 = sub_140005df0(_Buffer_3, 0x10000, 0);
        
        var_a8_1 = rax_13;
        *(&var_a8_1 + 8) = rax_13;
        _Buffer_1 = _Buffer;
        int64_t* _Buffer_2 = _Buffer;
        sub_140002ff0(&var_b8, &_Buffer_1);
        free(_Buffer);
        
        if (!var_68_1)
        {
            int16_t rax_14 = *(&var_b8 + 0xe);
            
            if (rax_14 == 3)
            {
                char* _Str_3 = *(&var_b8 + 8) & 0xffffffffffff;
                
                while (true)
                {
                    if (rax_14 != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                    
                    if (_Str_3 == (var_b8 << 5) + (*(&var_b8 + 8) & 0xffffffffffff))
                        break;
                    
                    if (!(*(_Str_3 + 0xe) & 0x400))
                        _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
                    
                    char* _Str_1;
                    
                    if (!(*(_Str_3 + 0xe) & 0x1000))
                        _Str_1 = *(_Str_3 + 8) & 0xffffffffffff;
                    else
                        _Str_1 = _Str_3;
                    
                    int128_t var_d8;
                    __builtin_memset(&var_d8, 0, 0x20);
                    sub_140004b90(&var_d8, _Str_1, strlen(_Str_1));
                    var_178 = {0};
                    int64_t var_168_2 = 0;
                    int64_t rdx_12 = 0xf;
                    int64_t var_160_2 = 0xf;
                    var_178 = 0;
                    int64_t var_c8;
                    
                    if (var_c8 < 0x10)
                        goto label_14000a574;
                    
                    if (var_c8 > 0x7fffffffffffffff)
                    {
                        sub_140010920();
                        /* no return */
                    }
                    
                    int64_t rdi_6 = var_c8 | 0xf;
                    uint64_t rax_18;
                    char* rax_19;
                    
                    if (rdi_6 <= 0x7fffffffffffffff)
                    {
                        if (rdi_6 < 0x16)
                            rdi_6 = 0x16;
                        
                        if (rdi_6 == -1)
                        {
                            rax_19 = nullptr;
                            goto label_14000a555;
                        }
                        
                        if (rdi_6 + 1 < 0x1000)
                        {
                            rax_19 = operator new(rdi_6 + 1);
                            goto label_14000a555;
                        }
                        
                        rax_18 = rdi_6 + 0x28;
                        
                        if (rax_18 > rdi_6 + 1)
                            goto label_14000a531;
                        
                        stdext::threads::_Throw_lock_error();
                        /* no return */
                    }
                    
                    rdi_6 = 0x7fffffffffffffff;
                    rax_18 = -0x7fffffffffffffd9;
                label_14000a531:
                    int64_t rax_20 = operator new(rax_18);
                    
                    if (rax_20)
                    {
                        rax_19 = (rax_20 + 0x27) & 0xffffffffffffffe0;
                        *(rax_19 - 8) = rax_20;
                    label_14000a555:
                        var_160_2 = rdi_6;
                        *rax_19 = var_178;
                        var_178 = rax_19;
                        var_168_2 = 0;
                        rdx_12 = var_160_2;
                    label_14000a574:
                        int64_t rdi_7 = 0;
                        int128_t* r14_2 = var_d8;
                        int64_t var_c0;
                        
                        if (var_c8)
                        {
                            do
                            {
                                int128_t* rax_22 = &var_d8;
                                
                                if (var_c0 > 0xf)
                                    rax_22 = r14_2;
                                
                                char r9_2 = *(rax_22 + rdi_7);
                                
                                if (r9_2 != 0x22 && r9_2 != 0x2c)
                                {
                                    int64_t rcx_31 = var_168_2;
                                    
                                    if (rcx_31 >= rdx_12)
                                        sub_140004f10(&var_178, 1, 0, r9_2);
                                    else
                                    {
                                        var_168_2 = rcx_31 + 1;
                                        int128_t* rax_24 = &var_178;
                                        
                                        if (rdx_12 > 0xf)
                                            rax_24 = var_178;
                                        
                                        *(rax_24 + rcx_31) = r9_2;
                                        *(rax_24 + rcx_31 + 1) = 0;
                                    }
                                    
                                    rdx_12 = var_160_2;
                                }
                                
                                rdi_7 += 1;
                            } while (rdi_7 < var_c8);
                        }
                        
                        uint128_t var_158 = {0};
                        int64_t var_148_1 = 0;
                        int64_t var_140_1 = 0xf;
                        var_158 = 0;
                        int16_t rax_25 = *(_Str_3 + 0x1e);
                        char* var_f8;
                        char* _Str_2;
                        
                        if (!(0x400 & rax_25))
                        {
                            if (rax_25 & 8)
                            {
                                if (!(_Str_3[0x1e] & 8))
                                    _wassert(u"IsBool()", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x498);
                                
                                _Str_2 = "false";
                                
                                if (*(_Str_3 + 0x1e) == 0xa)
                                    _Str_2 = "true";
                                
                                goto label_14000a694;
                            }
                            
                            char* r10_1;
                            
                            if (rax_25 & 0x20)
                            {
                                if (!(_Str_3[0x1e] & 0x20))
                                    _wassert(u"data_.f.flags & kIntFlag", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x719);
                                
                                uint32_t i_5 = *(_Str_3 + 0x10);
                                r10_1 = (&var_128 + 5);
                                
                                if (i_5 >= 0)
                                {
                                    uint32_t i;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i = i_5 / 0xa;
                                        i_5 -= i * 0xa;
                                        i_5 += 0x30;
                                        *r10_1 = i_5;
                                        i_5 = i;
                                    } while (i);
                                }
                                else
                                {
                                    int32_t i_4 = -(i_5);
                                    int32_t i_1;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i_1 = i_4 / 0xa;
                                        i_4 -= i_1 * 0xa;
                                        i_4 += 0x30;
                                        *r10_1 = i_4;
                                        i_4 = i_1;
                                    } while (i_1);
                                    r10_1 -= 1;
                                    *r10_1 = 0x2d;
                                }
                                
                                goto label_14000a89a;
                            }
                            
                            if (!TEST_BITW(rax_25, 9))
                            {
                                int64_t var_148_3 = 0;
                                int64_t var_140_3 = 0xf;
                                var_158 = 0;
                            label_14000aa08:
                                
                                if (rdx_12 > 0xf)
                                {
                                    void* rcx_56 = var_178;
                                    
                                    if (rdx_12 + 1 >= 0x1000)
                                    {
                                        void* rax_42 = *(rcx_56 - 8);
                                        
                                        if (rcx_56 - rax_42 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_56 = rax_42;
                                    }
                                    
                                    sub_140014cdc(rcx_56);
                                }
                                
                                var_178 = 0;
                                int64_t var_160_3 = 0xf;
                                int64_t var_168_3 = 0;
                                
                                if (var_c0 > 0xf)
                                {
                                    if (var_c0 + 1 >= 0x1000)
                                    {
                                        int128_t* rax_43 = *(r14_2 - 8);
                                        
                                        if (r14_2 - rax_43 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        r14_2 = rax_43;
                                    }
                                    
                                    sub_140014cdc(r14_2);
                                }
                                
                                _Str_3 = &_Str_3[0x20];
                                rax_14 = *(&var_b8 + 0xe);
                                continue;
                            }
                            else
                            {
                                if (!(_Str_3[0x1e] & 0x10))
                                    _wassert(u"IsNumber()", 
                                        u".\rapidjson\include\rapidjson/document.h", 0x722);
                                
                                int16_t rax_29 = *(_Str_3 + 0x1e);
                                uint128_t zmm0_2;
                                
                                if (TEST_BITW(rax_29, 9))
                                    zmm0_2 = *(_Str_3 + 0x10);
                                else if (rax_29 & 0x20)
                                    zmm0_2 = _mm_cvtepi32_pd(*(_Str_3 + 0x10));
                                else if (rax_29 & 0x40)
                                    zmm0_2 = *(_Str_3 + 0x10);
                                else if (rax_29 >= 0)
                                {
                                    if (!TEST_BITW(rax_29, 8))
                                        _wassert(u"(data_.f.flags & kUint64Flag) != 0", 
                                            u".\rapidjson\include\rapidjson/document.h", 0x727);
                                    
                                    int64_t rcx_37 = *(_Str_3 + 0x10);
                                    
                                    if (rcx_37 < 0)
                                    {
                                        zmm0_2 = rcx_37 >> 1 | (rcx_37 & 1);
                                        zmm0_2 = zmm0_2 + zmm0_2;
                                    }
                                    else
                                        zmm0_2 = rcx_37;
                                }
                                else
                                    zmm0_2 = *(_Str_3 + 0x10);
                                
                                int32_t i_7 = zmm0_2;
                                r10_1 = (&var_128 + 5);
                                
                                if (i_7 >= 0)
                                {
                                    int32_t i_2;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i_2 = i_7 / 0xa;
                                        i_7 -= i_2 * 0xa;
                                        i_7 += 0x30;
                                        *r10_1 = i_7;
                                        i_7 = i_2;
                                    } while (i_2);
                                }
                                else
                                {
                                    int32_t i_6 = -(i_7);
                                    int32_t i_3;
                                    
                                    do
                                    {
                                        r10_1 -= 1;
                                        i_3 = i_6 / 0xa;
                                        i_6 -= i_3 * 0xa;
                                        i_6 += 0x30;
                                        *r10_1 = i_6;
                                        i_6 = i_3;
                                    } while (i_3);
                                    r10_1 -= 1;
                                    *r10_1 = 0x2d;
                                }
                                
                            label_14000a89a:
                                sub_1400010f0(&var_f8, r10_1, (&var_128 + 5));
                                
                                if (var_140_1 > 0xf)
                                {
                                    void* rcx_42 = var_158;
                                    
                                    if (var_140_1 + 1 >= 0x1000)
                                    {
                                        void* rax_36 = *(rcx_42 - 8);
                                        
                                        if (rcx_42 - rax_36 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_42 = rax_36;
                                    }
                                    
                                    sub_140014cdc(rcx_42);
                                }
                                
                                int128_t var_e8;
                                var_148_1 = var_e8;
                                var_158 = var_f8;
                            }
                        }
                        else
                        {
                            _Str_2 = &_Str_3[0x10];
                            
                            if (!(*(_Str_2 + 0xe) & 0x400))
                                _wassert(u"IsString()", 
                                    u".\rapidjson\include\rapidjson/document.h", 0x73d);
                            
                            if (!(*(_Str_2 + 0xe) & 0x1000))
                                _Str_2 = *(_Str_2 + 8) & 0xffffffffffff;
                            
                        label_14000a694:
                            sub_140004a20(&var_158, _Str_2, strlen(_Str_2));
                        }
                        int64_t* rcx_46 =
                            *sub_140005550(&data_1400218d0, &_Buffer_1, &var_178) + 0x30;
                        
                        if (rcx_46 != &var_158)
                        {
                            uint128_t* rdx_23 = &var_158;
                            
                            if (var_140_1 > 0xf)
                                rdx_23 = var_158;
                            
                            sub_140004a20(rcx_46, rdx_23, var_148_1);
                        }
                        
                        int64_t* rcx_49 = *sub_1400057a0(&data_1400218d0, &var_198, 
                            sub_140010b70(&var_f8, &var_178)) + 0x30;
                        
                        if (rcx_49 != &var_158)
                        {
                            uint128_t* rdx_26 = &var_158;
                            
                            if (var_140_1 > 0xf)
                                rdx_26 = var_158;
                            
                            sub_140004a20(rcx_49, rdx_26, var_148_1);
                        }
                        
                        int64_t var_e0;
                        
                        if (var_e0 > 0xf)
                        {
                            char* rcx_50 = var_f8;
                            
                            if (var_e0 + 1 >= 0x1000)
                            {
                                char* rax_40 = *(rcx_50 - 8);
                                
                                if (rcx_50 - rax_40 - 8 > 0x1f)
                                    trap(0xd);
                                
                                rcx_50 = rax_40;
                            }
                            
                            sub_140014cdc(rcx_50);
                        }
                        
                        if (var_140_1 <= 0xf)
                            goto label_14000a9dd;
                        
                        void* rcx_53 = var_158;
                        
                        if (var_140_1 + 1 < 0x1000)
                            goto label_14000a9d8;
                        
                        void* rax_41 = *(rcx_53 - 8);
                        
                        if (rcx_53 - rax_41 - 8 <= 0x1f)
                        {
                            rcx_53 = rax_41;
                        label_14000a9d8:
                            sub_140014cdc(rcx_53);
                        label_14000a9dd:
                            int64_t var_148_2 = 0;
                            int64_t var_140_2 = 0xf;
                            var_158 = 0;
                            rdx_12 = var_160_2;
                            goto label_14000aa08;
                        }
                    }
                    
                    trap(0xd);
                }
            }
        }
        
        sub_140006350(&var_b8);
        break;
    }
    
    int64_t result = result_1;
    
    if (result > 0xf)
    {
        char* rcx_65;
        
        if (result + 1 < 0x1000)
            rcx_65 = var_118;
        else
        {
            char* rax_44 = var_118;
            rcx_65 = *(rax_44 - 8);
            
            if (rax_44 - rcx_65 - 8 > 0x1f)
                trap(0xd);
        }
        
        result = sub_140014cdc(rcx_65);
    }
    
    __security_check_cookie(rax_1 ^ &var_1d8);
    return result;
}

BOOL sub_14000ab40(HWND arg1)
{
    void var_7b8;
    int64_t rax_1 = __security_cookie ^ &var_7b8;
    HWND hWnd = arg1;
    FILE* _Stream;
    _Stream = 0;
    char* _EndPtr;
    _EndPtr = 0;
    OPENFILENAMEA param0;
    param0.lStructSize = 0;
    param0.hwndOwner = 0;
    param0.hInstance = 0;
    param0.lpstrFilter = 0;
    param0.lpstrCustomFilter = 0;
    param0.nMaxCustFilter = 0;
    param0.nFilterIndex = 0;
    param0.lpstrFile = 0;
    param0.nMaxFile = 0;
    param0.lpstrFileTitle = 0;
    param0.nMaxFileTitle = 0;
    param0.lpstrInitialDir = 0;
    param0.lpstrTitle = 0;
    param0.Flags = 0;
    param0.nFileOffset = 0;
    param0.nFileExtension = 0;
    param0.lpstrDefExt = 0;
    param0.lCustData = 0;
    param0.lpfnHook = 0;
    param0.lpTemplateName = 0;
    param0.pvReserved = 0;
    param0.dwReserved = 0;
    param0.FlagsEx = 0;
    char var_168[0x110];
    memset(&var_168, 0, 0x104);
    param0.lStructSize = 0x98;
    param0.hwndOwner = hWnd;
    param0.lpstrFile = &var_168;
    param0.nMaxFile = 0x104;
    param0.lpstrFilter = "JSON (*.json)";
    param0.nFilterIndex = 1;
    param0.Flags = 0x1800;
    BOOL result = GetOpenFileNameA(&param0);
    
    if (result)
    {
        char* _Str1 = strrchr(&var_168, 0x2e);
        int32_t rax_2;
        
        if (_Str1)
            rax_2 = _stricmp(_Str1, ".txt");
        
        int64_t _Buffer_1;
        void* text;
        char text_1[0x100];
        
        if (!_Str1 || rax_2)
        {
            _Stream = 0;
            fopen_s(&_Stream, &var_168, "r");
            FILE* _Stream_1 = _Stream;
            
            if (_Stream_1)
            {
                fseek(_Stream_1, 0, 2);
                int32_t rax_101 = ftell(_Stream);
                fseek(_Stream, 0, 0);
                int64_t _Buffer = malloc(rax_101 + 1);
                *(fread(_Buffer, 1, rax_101, _Stream) + _Buffer) = 0;
                fclose(_Stream);
                _Buffer_1 = _Buffer;
                int64_t _Buffer_2 = _Buffer;
                sub_140002ff0(&data_140021000, &_Buffer_1);
                free(_Buffer);
                int64_t rax_103 = data_140021050;
                void** rcx_136;
                char rdx_76;
                
                if (rax_103)
                {
                    if (rax_103 <= 0x11)
                        switch (rax_103)
                        {
                            case 0x11:
                            {
                                /* nop */
                                break;
                            }
                        }
                    
                    sscanf_s(&text, "JSON Parse Error at offset %u:\n%s", data_140021058);
                    MessageBoxA(hWnd, &text, "JSON Parse Error", MB_ICONHAND);
                    data_1400214b1 = 0;
                    rdx_76 = 1;
                    rcx_136 = &text;
                }
                else if (*(data_140021000 + 0xe) == 3)
                {
                    data_1400214b1 = 1;
                    sub_14000da60();
                    
                    if (*(data_140021000 + 0xe) != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
                    
                    sub_140013920(&text_1, 0x100, "JSON loaded successfully! Found %d flags", 
                        *data_140021000);
                    MessageBoxA(hWnd, &text_1, "Success", MB_ICONASTERISK);
                    rdx_76 = 0;
                    rcx_136 = &text_1;
                }
                else
                {
                    MessageBoxA(hWnd, "JSON must be an object with key-value pairs!", 
                        "Invalid JSON", MB_ICONHAND);
                    data_1400214b1 = 0;
                    rdx_76 = 1;
                    rcx_136 = "Invalid JSON: Must be an object";
                }
                
                result = sub_14000c610(rcx_136, rdx_76);
            }
            else
                result = MessageBoxA(hWnd, "Failed to open file!", "Error", MB_ICONHAND);
        }
        else
        {
            sub_140005ee0(&text, &var_168, 1, 0x40, 1);
            int64_t var_470;
            void var_458;
            int64_t var_3d8;
            
            if (var_3d8)
            {
                int128_t var_4e8 = {0};
                *(&var_4e8 + 0xe) = 0;
                int128_t var_4d8_1 = {0};
                int128_t var_4c8_1 = {0};
                int128_t var_4b8_1 = {0};
                int64_t var_4a8_1 = 0;
                int64_t var_4a0_1 = 0x400;
                int32_t var_498_1 = 0;
                int64_t var_490_1 = 0;
                int64_t* rax_3 = operator new(0x18);
                int64_t* var_778_1 = rax_3;
                int64_t* rax_4;
                
                if (!rax_3)
                    rax_4 = nullptr;
                else
                    rax_4 = sub_140005df0(rax_3, 0x10000, 0);
                
                int64_t* var_778_2 = rax_4;
                var_4d8_1 = rax_4;
                *(&var_4d8_1 + 8) = rax_4;
                var_4e8 = {0};
                *(&var_4e8 + 0xe) = 3;
                
                if (!rax_4)
                {
                    _wassert(u"allocator_", u".\rapidjson\include\rapidjson/document.h", 0xaed);
                    var_778_2 = var_4d8_1;
                }
                
                int128_t var_5c8 = {0};
                char* var_5b8_1 = nullptr;
                void* var_5b0_1 = 0xf;
                var_5c8 = 0;
                int64_t* rax_8 =
                    sub_140005aa0(&text, &var_5c8, std::ios::widen(*(text + 4) + &text, 0xa));
                uint8_t rax_9;
                void* rdx_4;
                rax_9 = std::ios_base(*(*rax_8 + 4) + rax_8);
                int64_t var_5a0;
                
                if (rax_9)
                {
                    uint8_t i;
                    
                    do
                    {
                        char* r14_1 = var_5b8_1;
                        int128_t* rdi_1 = &var_5c8;
                        int128_t* r15_1 = var_5c8;
                        void* r12_1 = var_5b0_1;
                        
                        if (r12_1 > 0xf)
                            rdi_1 = r15_1;
                        
                        if (r14_1)
                        {
                            char var_6c8[0x10];
                            void* rbx_1;
                            
                            if (&r14_1[4] < 0x10)
                            {
                                int64_t rsi = r14_1 + rdi_1;
                                memset(&var_6c8, 0, 0x100);
                                
                                for (char const* const j = " \t\r\n"; j != &data_140018ef4[4]; 
                                        j = &j[1])
                                    var_6c8[*j] = 1;
                                
                                int128_t* rbx_2 = rdi_1;
                                
                                if (rdi_1 < rsi)
                                {
                                    while (var_6c8[*rbx_2])
                                    {
                                        rbx_2 += 1;
                                        
                                        if (rbx_2 >= rsi)
                                            goto label_14000bef1;
                                    }
                                    
                                    rbx_1 = rbx_2 - rdi_1;
                                    goto label_14000aeaa;
                                }
                            }
                            else
                            {
                                void* rax_11;
                                rax_11 = sub_140014b60(rdi_1, r14_1, " \t\r\n", 4);
                                rbx_1 = rax_11;
                                r12_1 = var_5b0_1;
                                r14_1 = var_5b8_1;
                                r15_1 = var_5c8;
                            label_14000aeaa:
                                
                                if (rbx_1 != -1)
                                {
                                    int128_t* rdi_2 = &var_5c8;
                                    
                                    if (r12_1 > 0xf)
                                        rdi_2 = r15_1;
                                    
                                    void* r8_2;
                                    
                                    if (r14_1)
                                    {
                                        void* rsi_1 = -ffffffffffffffff;
                                        
                                        if (&r14_1[-1] < -1)
                                            rsi_1 = &r14_1[-1];
                                        
                                        if (rsi_1 + 5 < 0x10)
                                        {
                                            memset(&var_6c8, 0, 0x100);
                                            
                                            for (char const* const j_1 = " \t\r\n"; 
                                                    j_1 != &data_140018ef4[4]; j_1 = &j_1[1])
                                                var_6c8[*j_1] = 1;
                                            
                                            char* r8_3 = rsi_1 + rdi_2;
                                            
                                            while (var_6c8[*r8_3])
                                            {
                                                if (r8_3 == rdi_2)
                                                    goto label_14000aec8;
                                                
                                                r8_3 -= 1;
                                            }
                                            
                                            r8_2 = r8_3 - rdi_2;
                                        }
                                        else
                                        {
                                            r8_2 = j_sub_140013980(rdi_2, rsi_1 + 1, " \t\r\n", 4);
                                            r12_1 = var_5b0_1;
                                            r14_1 = var_5b8_1;
                                            r15_1 = var_5c8;
                                        }
                                    }
                                    else
                                    {
                                    label_14000aec8:
                                        r8_2 = -ffffffffffffffff;
                                    }
                                    
                                    int128_t var_508;
                                    __builtin_memset(&var_508, 0, 0x20);
                                    
                                    if (r14_1 < rbx_1)
                                    {
                                        sub_140010960();
                                        /* no return */
                                    }
                                    
                                    char* r8_5 = r8_2 - rbx_1 + 1;
                                    char* r14_2 = r14_1 - rbx_1;
                                    
                                    if (r14_2 < r8_5)
                                        r8_5 = r14_2;
                                    
                                    int128_t* rdx_7 = &var_5c8;
                                    
                                    if (r12_1 > 0xf)
                                        rdx_7 = r15_1;
                                    
                                    sub_140004b90(&var_508, rdx_7 + rbx_1, r8_5);
                                    int32_t r12_3 = _Stream | 0x10;
                                    _Stream = r12_3;
                                    
                                    if (var_5b0_1 > 0xf)
                                    {
                                        void* rcx_18 = var_5c8;
                                        
                                        if (var_5b0_1 + 1 >= 0x1000)
                                        {
                                            void* rax_20 = *(rcx_18 - 8);
                                            
                                            if (rcx_18 - rax_20 - 8 > 0x1f)
                                                trap(0xd);
                                            
                                            rcx_18 = rax_20;
                                        }
                                        
                                        sub_140014cdc(rcx_18);
                                    }
                                    
                                    int128_t zmm0_3 = var_508;
                                    var_5c8 = zmm0_3;
                                    int64_t var_4f8_1;
                                    uint128_t zmm1 = var_4f8_1;
                                    var_5b8_1 = zmm1;
                                    char* rax_21 = zmm1;
                                    int128_t* rsi_2 = &var_5c8;
                                    int128_t* rcx_21 = zmm0_3;
                                    rdx_4 = _mm_bsrli_si128(zmm1, 8);
                                    
                                    if (rdx_4 > 0xf)
                                        rsi_2 = rcx_21;
                                    
                                    if (!rax_21)
                                        goto label_14000b0a4;
                                    
                                    int64_t rbx_3 = rsi_2 + rax_21;
                                    uint8_t (* rax_22)[0x20] = j_sub_140014000(rsi_2, rbx_3, 0x3d);
                                    char* rdi_4;
                                    
                                    if (rax_22 != rbx_3)
                                        rdi_4 = rax_22 - rsi_2;
                                    
                                    if (rax_22 != rbx_3 && rdi_4 != -1)
                                    {
                                    label_14000b0ea:
                                        int128_t var_548;
                                        __builtin_memset(&var_548, 0, 0x20);
                                        char* r8_7 = rdi_4;
                                        
                                        if (var_5b8_1 < rdi_4)
                                            r8_7 = var_5b8_1;
                                        
                                        int128_t* rdx_13 = &var_5c8;
                                        
                                        if (var_5b0_1 > 0xf)
                                            rdx_13 = var_5c8;
                                        
                                        sub_140004b90(&var_548, rdx_13, r8_7);
                                        int32_t r12_4 = r12_3 | 0x40;
                                        _EndPtr = r12_4;
                                        int128_t var_598;
                                        __builtin_memset(&var_598, 0, 0x20);
                                        
                                        if (var_5b8_1 < &rdi_4[1])
                                        {
                                            sub_140010960();
                                            /* no return */
                                        }
                                        
                                        char* rax_25 = var_5b8_1 - &rdi_4[1];
                                        char* r8_8 = -ffffffffffffffff;
                                        
                                        if (rax_25 < -1)
                                            r8_8 = rax_25;
                                        
                                        int128_t* rdx_14 = &var_5c8;
                                        
                                        if (var_5b0_1 > 0xf)
                                            rdx_14 = var_5c8;
                                        
                                        sub_140004b90(&var_598, rdx_14 + &rdi_4[1], r8_8);
                                        int32_t r12_5 = r12_4 | 0x20;
                                        _EndPtr = r12_5;
                                        void* var_538_1;
                                        void* r15_2 = var_538_1;
                                        int128_t* rsi_4 = &var_548;
                                        int128_t* r14_3 = var_548;
                                        void* var_530;
                                        void* r13_1 = var_530;
                                        
                                        if (r13_1 > 0xf)
                                            rsi_4 = r14_3;
                                        
                                        void* rbx_5;
                                        
                                        if (!r15_2)
                                        {
                                        label_14000b272:
                                            rbx_5 = -ffffffffffffffff;
                                        }
                                        else if (r15_2 + 4 < 0x10)
                                        {
                                            int64_t rdi_7 = r15_2 + rsi_4;
                                            memset(&var_6c8, 0, 0x100);
                                            
                                            for (char const* const j_2 = " \t\r\n"; 
                                                    j_2 != &data_140018ef4[4]; j_2 = &j_2[1])
                                                var_6c8[*j_2] = 1;
                                            
                                            r13_1 = var_530;
                                            int128_t* rbx_6 = rsi_4;
                                            
                                            if (rsi_4 >= rdi_7)
                                            {
                                            label_14000b272_1:
                                                rbx_5 = -ffffffffffffffff;
                                            }
                                            else
                                            {
                                                while (var_6c8[*rbx_6])
                                                {
                                                    rbx_6 += 1;
                                                    
                                                    if (rbx_6 >= rdi_7)
                                                        goto label_14000b272_1;
                                                }
                                                
                                                rbx_5 = rbx_6 - rsi_4;
                                            }
                                        }
                                        else
                                        {
                                            rbx_5 = sub_140014b60(rsi_4, r15_2, " \t\r\n", 4);
                                            r13_1 = var_530;
                                            r15_2 = var_538_1;
                                            r14_3 = var_548;
                                        }
                                        
                                        int128_t* rdi_8 = &var_548;
                                        
                                        if (r13_1 > 0xf)
                                            rdi_8 = r14_3;
                                        
                                        void* r8_9;
                                        
                                        if (r15_2)
                                        {
                                            void* rsi_5 = -ffffffffffffffff;
                                            
                                            if (r15_2 - 1 < -1)
                                                rsi_5 = r15_2 - 1;
                                            
                                            if (rsi_5 + 5 < 0x10)
                                            {
                                                memset(&var_6c8, 0, 0x100);
                                                
                                                for (char const* const j_3 = " \t\r\n"; 
                                                        j_3 != &data_140018ef4[4]; j_3 = &j_3[1])
                                                    var_6c8[*j_3] = 1;
                                                
                                                r13_1 = var_530;
                                                char* r8_10 = rsi_5 + rdi_8;
                                                
                                                while (var_6c8[*r8_10])
                                                {
                                                    if (r8_10 == rdi_8)
                                                        goto label_14000b28d;
                                                    
                                                    r8_10 -= 1;
                                                }
                                                
                                                r8_9 = r8_10 - rdi_8;
                                            }
                                            else
                                            {
                                                r8_9 =
                                                    j_sub_140013980(rdi_8, rsi_5 + 1, " \t\r\n", 4);
                                                r13_1 = var_530;
                                                r15_2 = var_538_1;
                                                r14_3 = var_548;
                                            }
                                        }
                                        else
                                        {
                                        label_14000b28d:
                                            r8_9 = -ffffffffffffffff;
                                        }
                                        
                                        int64_t var_4f0_1;
                                        int128_t var_488;
                                        int128_t* rbx_7;
                                        int32_t r12_6;
                                        
                                        if (rbx_5 != -1)
                                        {
                                            __builtin_memset(&var_488, 0, 0x20);
                                            
                                            if (r15_2 < rbx_5)
                                            {
                                                sub_140010960();
                                                /* no return */
                                            }
                                            
                                            char* r8_12 = r8_9 - rbx_5 + 1;
                                            char* r15_3 = r15_2 - rbx_5;
                                            
                                            if (r15_3 < r8_12)
                                                r8_12 = r15_3;
                                            
                                            int128_t* rdx_18 = &var_548;
                                            
                                            if (r13_1 > 0xf)
                                                rdx_18 = r14_3;
                                            
                                            sub_140004b90(&var_488, rdx_18 + rbx_5, r8_12);
                                            rbx_7 = &var_488;
                                            r12_6 = r12_5 | 0x102;
                                            r13_1 = var_530;
                                            r14_3 = var_548;
                                        }
                                        else
                                        {
                                            var_508 = {0};
                                            int64_t var_4f8_2 = 0;
                                            var_4f0_1 = 0xf;
                                            var_508 = 0;
                                            rbx_7 = &var_508;
                                            r12_6 = r12_5 | 1;
                                        }
                                        
                                        _EndPtr = r12_6;
                                        
                                        if (r13_1 > 0xf)
                                        {
                                            if (r13_1 + 1 >= 0x1000)
                                            {
                                                int128_t* rax_36 = *(r14_3 - 8);
                                                
                                                if (r14_3 - rax_36 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                r14_3 = rax_36;
                                            }
                                            
                                            sub_140014cdc(r14_3);
                                        }
                                        
                                        var_548 = *rbx_7;
                                        var_538_1 = rbx_7[1];
                                        rbx_7[1] = 0;
                                        *(rbx_7 + 0x18) = 0xf;
                                        *rbx_7 = 0;
                                        
                                        if (r12_6 & 2)
                                        {
                                            r12_6 &= 0xfffffffd;
                                            _EndPtr = r12_6;
                                            int64_t rdx_22 = var_470;
                                            
                                            if (rdx_22 > 0xf)
                                            {
                                                void* rcx_32 = var_488;
                                                
                                                if (rdx_22 + 1 >= 0x1000)
                                                {
                                                    void* rax_37 = *(rcx_32 - 8);
                                                    
                                                    if (rcx_32 - rax_37 - 8 > 0x1f)
                                                        trap(0xd);
                                                    
                                                    rcx_32 = rax_37;
                                                }
                                                
                                                sub_140014cdc(rcx_32);
                                            }
                                        }
                                        
                                        if (r12_6 & 1)
                                        {
                                            r12_6 &= 0xfffffffe;
                                            _EndPtr = r12_6;
                                            
                                            if (var_4f0_1 > 0xf)
                                            {
                                                void* rcx_35 = var_508;
                                                
                                                if (var_4f0_1 + 1 >= 0x1000)
                                                {
                                                    void* rax_38 = *(rcx_35 - 8);
                                                    
                                                    if (rcx_35 - rax_38 - 8 > 0x1f)
                                                        trap(0xd);
                                                    
                                                    rcx_35 = rax_38;
                                                }
                                                
                                                sub_140014cdc(rcx_35);
                                            }
                                        }
                                        
                                        void* var_588_1;
                                        void* r15_4 = var_588_1;
                                        int128_t* rdi_9 = &var_598;
                                        int128_t* r14_6 = var_598;
                                        int64_t var_580_1;
                                        int64_t r13_2 = var_580_1;
                                        
                                        if (r13_2 > 0xf)
                                            rdi_9 = r14_6;
                                        
                                        void* rbx_8;
                                        
                                        if (!r15_4)
                                        {
                                        label_14000b5b2:
                                            rbx_8 = -ffffffffffffffff;
                                        }
                                        else if (r15_4 + 4 < 0x10)
                                        {
                                            int64_t rsi_6 = r15_4 + rdi_9;
                                            memset(&var_6c8, 0, 0x100);
                                            
                                            for (char const* const j_4 = " \t\r\n"; 
                                                    j_4 != &data_140018ef4[4]; j_4 = &j_4[1])
                                                var_6c8[*j_4] = 1;
                                            
                                            r13_2 = var_580_1;
                                            int128_t* rbx_9 = rdi_9;
                                            
                                            if (rdi_9 >= rsi_6)
                                            {
                                            label_14000b5b2_1:
                                                rbx_8 = -ffffffffffffffff;
                                            }
                                            else
                                            {
                                                while (var_6c8[*rbx_9])
                                                {
                                                    rbx_9 += 1;
                                                    
                                                    if (rbx_9 >= rsi_6)
                                                        goto label_14000b5b2_1;
                                                }
                                                
                                                rbx_8 = rbx_9 - rdi_9;
                                            }
                                        }
                                        else
                                        {
                                            rbx_8 = sub_140014b60(rdi_9, r15_4, " \t\r\n", 4);
                                            r13_2 = var_580_1;
                                            r15_4 = var_588_1;
                                            r14_6 = var_598;
                                        }
                                        
                                        int128_t* rdi_10 = &var_598;
                                        
                                        if (r13_2 > 0xf)
                                            rdi_10 = r14_6;
                                        
                                        void* r8_13;
                                        
                                        if (r15_4)
                                        {
                                            void* rsi_7 = -ffffffffffffffff;
                                            
                                            if (r15_4 - 1 < -1)
                                                rsi_7 = r15_4 - 1;
                                            
                                            if (rsi_7 + 5 < 0x10)
                                            {
                                                memset(&var_6c8, 0, 0x100);
                                                
                                                for (char const* const j_5 = " \t\r\n"; 
                                                        j_5 != &data_140018ef4[4]; j_5 = &j_5[1])
                                                    var_6c8[*j_5] = 1;
                                                
                                                r13_2 = var_580_1;
                                                char* r8_14 = rsi_7 + rdi_10;
                                                
                                                while (var_6c8[*r8_14])
                                                {
                                                    if (r8_14 == rdi_10)
                                                        goto label_14000b5cd;
                                                    
                                                    r8_14 -= 1;
                                                }
                                                
                                                r8_13 = r8_14 - rdi_10;
                                            }
                                            else
                                            {
                                                r8_13 = j_sub_140013980(rdi_10, rsi_7 + 1, 
                                                    " \t\r\n", 4);
                                                r13_2 = var_580_1;
                                                r15_4 = var_588_1;
                                                r14_6 = var_598;
                                            }
                                        }
                                        else
                                        {
                                        label_14000b5cd:
                                            r8_13 = -ffffffffffffffff;
                                        }
                                        
                                        int128_t* rbx_10;
                                        int32_t r12_7;
                                        
                                        if (rbx_8 != -1)
                                        {
                                            __builtin_memset(&var_508, 0, 0x20);
                                            
                                            if (r15_4 < rbx_8)
                                            {
                                                sub_140010960();
                                                /* no return */
                                            }
                                            
                                            char* r8_16 = r8_13 - rbx_8 + 1;
                                            char* r15_5 = r15_4 - rbx_8;
                                            
                                            if (r15_5 < r8_16)
                                                r8_16 = r15_5;
                                            
                                            int128_t* rdx_30 = &var_598;
                                            
                                            if (r13_2 > 0xf)
                                                rdx_30 = r14_6;
                                            
                                            sub_140004b90(&var_508, rdx_30 + rbx_8, r8_16);
                                            rbx_10 = &var_508;
                                            r12_7 = r12_6 | 0x88;
                                            r13_2 = var_580_1;
                                            r14_6 = var_598;
                                        }
                                        else
                                        {
                                            var_488 = {0};
                                            int64_t var_478_1 = 0;
                                            var_470 = 0xf;
                                            var_488 = 0;
                                            rbx_10 = &var_488;
                                            r12_7 = r12_6 | 4;
                                        }
                                        
                                        _Stream = r12_7;
                                        
                                        if (r13_2 > 0xf)
                                        {
                                            if (r13_2 + 1 >= 0x1000)
                                            {
                                                int128_t* rax_49 = *(r14_6 - 8);
                                                
                                                if (r14_6 - rax_49 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                r14_6 = rax_49;
                                            }
                                            
                                            sub_140014cdc(r14_6);
                                        }
                                        
                                        var_598 = *rbx_10;
                                        var_588_1 = rbx_10[1];
                                        rbx_10[1] = 0;
                                        *(rbx_10 + 0x18) = 0xf;
                                        *rbx_10 = 0;
                                        
                                        if (r12_7 & 8)
                                        {
                                            r12_7 &= 0xfffffff7;
                                            _Stream = r12_7;
                                            
                                            if (var_4f0_1 > 0xf)
                                            {
                                                void* rcx_44 = var_508;
                                                
                                                if (var_4f0_1 + 1 >= 0x1000)
                                                {
                                                    void* rax_50 = *(rcx_44 - 8);
                                                    
                                                    if (rcx_44 - rax_50 - 8 > 0x1f)
                                                        trap(0xd);
                                                    
                                                    rcx_44 = rax_50;
                                                }
                                                
                                                sub_140014cdc(rcx_44);
                                            }
                                        }
                                        
                                        if (r12_7 & 4)
                                        {
                                            _Stream = r12_7 & 0xfffffffb;
                                            int64_t rdx_37 = var_470;
                                            
                                            if (rdx_37 > 0xf)
                                            {
                                                void* rcx_47 = var_488;
                                                
                                                if (rdx_37 + 1 >= 0x1000)
                                                {
                                                    void* rax_51 = *(rcx_47 - 8);
                                                    
                                                    if (rcx_47 - rax_51 - 8 > 0x1f)
                                                        trap(0xd);
                                                    
                                                    rcx_47 = rax_51;
                                                }
                                                
                                                sub_140014cdc(rcx_47);
                                            }
                                        }
                                        
                                        int128_t var_528 = {0};
                                        int64_t var_518_1 = 0;
                                        int64_t var_510_1 = 0xf;
                                        var_528 = 0;
                                        sub_1400120b0(&var_528, var_538_1);
                                        int64_t rbx_11 = 0;
                                        
                                        if (var_538_1 > 0)
                                        {
                                            do
                                            {
                                                int128_t* rax_52 = &var_548;
                                                
                                                if (var_530 > 0xf)
                                                    rax_52 = var_548;
                                                
                                                char r9_1 = *(rax_52 + rbx_11);
                                                
                                                if (r9_1 != 0x22 && r9_1 != 0x2c)
                                                {
                                                    int64_t rcx_51 = var_518_1;
                                                    
                                                    if (rcx_51 >= var_510_1)
                                                        sub_140004f10(&var_528, 1, 0, r9_1);
                                                    else
                                                    {
                                                        var_518_1 = rcx_51 + 1;
                                                        int128_t* rax_54 = &var_528;
                                                        
                                                        if (var_510_1 > 0xf)
                                                            rax_54 = var_528;
                                                        
                                                        *(rax_54 + rcx_51) = r9_1;
                                                        *(rax_54 + rcx_51 + 1) = 0;
                                                    }
                                                }
                                                
                                                rbx_11 += 1;
                                            } while (rbx_11 < var_538_1);
                                        }
                                        
                                        int128_t var_578 = {0};
                                        int64_t var_568_1 = 0;
                                        int64_t var_560_1 = 0xf;
                                        var_578 = 0;
                                        sub_1400120b0(&var_578, var_588_1);
                                        int64_t rbx_12 = 0;
                                        
                                        if (var_588_1 > 0)
                                        {
                                            do
                                            {
                                                int128_t* rax_55 = &var_598;
                                                
                                                if (var_580_1 > 0xf)
                                                    rax_55 = var_598;
                                                
                                                char r9_2 = *(rax_55 + rbx_12);
                                                
                                                if (r9_2 != 0x22 && r9_2 != 0x2c)
                                                {
                                                    int64_t rcx_54 = var_568_1;
                                                    
                                                    if (rcx_54 >= var_560_1)
                                                        sub_140004f10(&var_578, 1, 0, r9_2);
                                                    else
                                                    {
                                                        var_568_1 = rcx_54 + 1;
                                                        int128_t* rax_57 = &var_578;
                                                        
                                                        if (var_560_1 > 0xf)
                                                            rax_57 = var_578;
                                                        
                                                        *(rax_57 + rcx_54) = r9_2;
                                                        *(rax_57 + rcx_54 + 1) = 0;
                                                    }
                                                }
                                                
                                                rbx_12 += 1;
                                            } while (rbx_12 < var_588_1);
                                        }
                                        
                                        if (var_518_1)
                                        {
                                            _Buffer_1 = {0};
                                            *(&var_5a0 + 6) = 0;
                                            int128_t* rax_58 = &var_528;
                                            
                                            if (var_510_1 > 0xf)
                                                rax_58 = var_528;
                                            
                                            int128_t* rsi_8 = &data_140018ea0;
                                            
                                            if (rax_58)
                                                rsi_8 = rax_58;
                                            
                                            if (!rax_58 && var_518_1)
                                                _wassert(u"str != 0 || len == 0u", 
                                                    u".\rapidjson\include\rapidjson/document.h", 
                                                    0x19c);
                                            
                                            uint64_t rdi_11 = var_518_1;
                                            int64_t* rbx_14;
                                            int64_t* r14_9;
                                            
                                            if (var_518_1 > 0xd)
                                            {
                                                *(&var_5a0 + 6) = 0xc05;
                                                _Buffer_1 = var_518_1;
                                                r14_9 = var_778_2;
                                                int64_t* rax_60 =
                                                    sub_14000c7a0(r14_9, var_518_1 + 1);
                                                rbx_14 = rax_60;
                                                var_5a0 = (var_5a0 & 0xffff000000000000) | rax_60;
                                                memcpy(rax_60, rsi_8, rdi_11);
                                            }
                                            else
                                            {
                                                *(&var_5a0 + 6) = 0x1c05;
                                                *(&var_5a0 + 5) = 0xd - var_518_1;
                                                rbx_14 = &_Buffer_1;
                                                memmove(&_Buffer_1, rsi_8, rdi_11);
                                                r14_9 = var_778_2;
                                            }
                                            
                                            *(rbx_14 + rdi_11) = 0;
                                            int128_t var_558 = {0};
                                            *(&var_558 + 0xe) = 0;
                                            int128_t* _Str1_1 = &var_578;
                                            
                                            if (var_560_1 > 0xf)
                                                _Str1_1 = var_578;
                                            
                                            int32_t rax_61 = _stricmp(_Str1_1, "true");
                                            int32_t rax_62;
                                            
                                            if (rax_61)
                                            {
                                                int128_t* _Str1_2 = &var_578;
                                                
                                                if (var_560_1 > 0xf)
                                                    _Str1_2 = var_578;
                                                
                                                rax_62 = _stricmp(_Str1_2, "false");
                                            }
                                            
                                            if (!rax_61 || !rax_62)
                                            {
                                                int128_t* _Str1_3 = &var_578;
                                                
                                                if (var_560_1 > 0xf)
                                                    _Str1_3 = var_578;
                                                
                                                int32_t rax_67 = _stricmp(_Str1_3, "true");
                                                var_558 = {0};
                                                int16_t rax_68 = -(rax_67);
                                                *(&var_558 + 0xe) = rax_68 - rax_68 + 0xa;
                                            }
                                            else
                                            {
                                                _EndPtr = 0;
                                                int128_t* _String = &var_578;
                                                
                                                if (var_560_1 > 0xf)
                                                    _String = var_578;
                                                
                                                int32_t rax_63 = strtol(_String, &_EndPtr, 0xa);
                                                char* _EndPtr_1 = _EndPtr;
                                                
                                                if (!_EndPtr_1 || *_EndPtr_1)
                                                {
                                                    uint64_t rbx_15 = var_568_1;
                                                    int128_t* rax_64 = &var_578;
                                                    
                                                    if (var_560_1 > 0xf)
                                                        rax_64 = var_578;
                                                    
                                                    int128_t* rsi_9 = &data_140018ea0;
                                                    
                                                    if (rax_64)
                                                        rsi_9 = rax_64;
                                                    
                                                    if (!rax_64 && rbx_15)
                                                        _wassert(u"str != 0 || len == 0u", 
                                                            u".\rapidjson\include\rapidjson/document.h", 
                                                            0x19c);
                                                    
                                                    if (rbx_15 > 0xd)
                                                    {
                                                        *(&var_558 + 0xe) = 0xc05;
                                                        var_558 = rbx_15;
                                                        char* rax_66 =
                                                            sub_14000c7a0(r14_9, rbx_15 + 1);
                                                        *(&var_558 + 8) = (*(&var_558 + 8)
                                                            & 0xffff000000000000) | rax_66;
                                                        memcpy(rax_66, rsi_9, rbx_15);
                                                        rax_66[rbx_15] = 0;
                                                    }
                                                    else
                                                    {
                                                        *(&var_558 + 0xe) = 0x1c05;
                                                        *(&var_558 + 0xd) = 0xd - rbx_15;
                                                        memmove(&var_558, rsi_9, rbx_15);
                                                        *(&var_558 + rbx_15) = 0;
                                                    }
                                                }
                                                else
                                                {
                                                    var_558 = {0};
                                                    var_558 = rax_63;
                                                    int16_t rcx_63 = 0xb6;
                                                    
                                                    if (rax_63 >= 0)
                                                        rcx_63 = 0x1f6;
                                                    
                                                    *(&var_558 + 0xe) = rcx_63;
                                                }
                                            }
                                            
                                            if (*(&var_4e8 + 0xe) != 3)
                                                _wassert(u"IsObject()", 
                                                    u".\rapidjson\include\rapidjson/document.h", 
                                                    0x56c);
                                            
                                            if (!(*(&var_5a0 + 6) & 0x400))
                                                _wassert(u"name.IsString()", 
                                                    u".\rapidjson\include\rapidjson/document.h", 
                                                    0x56d);
                                            
                                            int32_t rdx_51 = var_4e8;
                                            uint64_t rcx_70 = *(&var_4e8 + 4);
                                            int64_t rcx_71;
                                            
                                            if (rdx_51 < rcx_70)
                                                rcx_71 = *(&var_4e8 + 8);
                                            else
                                            {
                                                int32_t rbx_19;
                                                
                                                if (!rcx_70)
                                                {
                                                    rbx_19 = 0x10;
                                                label_14000c1f2:
                                                    void* rax_98 = sub_140004670(r14_9, 
                                                        *(&var_4e8 + 8) & 0xffffffffffff, rcx_70, 
                                                        rbx_19);
                                                    rcx_71 = (*(&var_4e8 + 8) & 0xffff000000000000)
                                                        | rax_98;
                                                    *(&var_4e8 + 8) = rcx_71;
                                                    *(&var_4e8 + 4) = rbx_19;
                                                    rdx_51 = var_4e8;
                                                }
                                                else
                                                {
                                                    rbx_19 = ((rcx_70 + 1) >> 1) + rcx_70;
                                                    
                                                    if (rbx_19 > rcx_70)
                                                        goto label_14000c1f2;
                                                    
                                                    rcx_71 = *(&var_4e8 + 8);
                                                }
                                            }
                                            
                                            uint64_t rax_70 = rdx_51 << 5;
                                            int64_t rcx_72 = rcx_71 & 0xffffffffffff;
                                            *(rcx_72 + rax_70) = _Buffer_1;
                                            *(&var_5a0 + 6) = 0;
                                            *(rcx_72 + rax_70 + 0x10) = var_558;
                                            *(&var_558 + 0xe) = 0;
                                            var_4e8 += 1;
                                        }
                                        
                                        if (var_560_1 > 0xf)
                                        {
                                            void* rcx_73 = var_578;
                                            
                                            if (var_560_1 + 1 >= 0x1000)
                                            {
                                                void* rax_71 = *(rcx_73 - 8);
                                                
                                                if (rcx_73 - rax_71 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                rcx_73 = rax_71;
                                            }
                                            
                                            sub_140014cdc(rcx_73);
                                        }
                                        
                                        var_578 = 0;
                                        int64_t var_560_2 = 0xf;
                                        int64_t var_568_2 = 0;
                                        
                                        if (var_510_1 > 0xf)
                                        {
                                            void* rcx_76 = var_528;
                                            
                                            if (var_510_1 + 1 >= 0x1000)
                                            {
                                                void* rax_72 = *(rcx_76 - 8);
                                                
                                                if (rcx_76 - rax_72 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                rcx_76 = rax_72;
                                            }
                                            
                                            sub_140014cdc(rcx_76);
                                        }
                                        
                                        var_528 = 0;
                                        int64_t var_510_2 = 0xf;
                                        int64_t var_518_2 = 0;
                                        
                                        if (var_580_1 > 0xf)
                                        {
                                            void* rcx_79 = var_598;
                                            
                                            if (var_580_1 + 1 >= 0x1000)
                                            {
                                                void* rax_73 = *(rcx_79 - 8);
                                                
                                                if (rcx_79 - rax_73 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                rcx_79 = rax_73;
                                            }
                                            
                                            sub_140014cdc(rcx_79);
                                        }
                                        
                                        var_598 = 0;
                                        int64_t var_580_2 = 0xf;
                                        int64_t var_588_2 = 0;
                                        
                                        if (var_530 > 0xf)
                                        {
                                            void* rcx_82 = var_548;
                                            
                                            if (var_530 + 1 >= 0x1000)
                                            {
                                                void* rax_74 = *(rcx_82 - 8);
                                                
                                                if (rcx_82 - rax_74 - 8 > 0x1f)
                                                    trap(0xd);
                                                
                                                rcx_82 = rax_74;
                                            }
                                            
                                            sub_140014cdc(rcx_82);
                                        }
                                    }
                                    else
                                    {
                                        rdx_4 = var_5b0_1;
                                        rax_21 = var_5b8_1;
                                        rcx_21 = var_5c8;
                                    label_14000b0a4:
                                        int128_t* rsi_3 = &var_5c8;
                                        
                                        if (rdx_4 > 0xf)
                                            rsi_3 = rcx_21;
                                        
                                        if (rax_21)
                                        {
                                            void* rbx_4 = rax_21 + rsi_3;
                                            uint8_t (* rax_23)[0x20] =
                                                j_sub_140014000(rsi_3, rbx_4, 0x3a);
                                            
                                            if (rax_23 != rbx_4)
                                            {
                                                rdi_4 = rax_23 - rsi_3;
                                                
                                                if (rdi_4 != -1)
                                                    goto label_14000b0ea;
                                            }
                                        }
                                    }
                                }
                            }
                        }
                        
                    label_14000bef1:
                        rdx_4 = 0xa;
                        int64_t* rax_77 = sub_140005aa0(&text, &var_5c8, 
                            std::ios::widen(*(text + 4) + &text, rdx_4));
                        i = std::ios_base(*(*rax_77 + 4) + rax_77);
                    } while (i);
                    hWnd = arg1;
                }
                
                if (!sub_140010a60(&var_458))
                    std::ios::setstate(*(text + 4) + &text, 2, 0);
                
                int32_t rcx_94 = *data_140021000;
                int32_t rdx_64 = *(data_140021000 + 4);
                int32_t r9_3 = *(data_140021000 + 8);
                int16_t r10_1 = *(data_140021000 + 0xc);
                int16_t r8_22 = *(data_140021000 + 0xe);
                *data_140021000 = var_4e8;
                *(data_140021000 + 4) = *(&var_4e8 + 4);
                *(data_140021000 + 8) = *(&var_4e8 + 8);
                *(data_140021000 + 0xc) = *(&var_4e8 + 0xc);
                *(data_140021000 + 0xe) = *(&var_4e8 + 0xe);
                var_4e8 = rcx_94;
                *(&var_4e8 + 4) = rdx_64;
                *(&var_4e8 + 8) = r9_3;
                *(&var_4e8 + 0xc) = r10_1;
                *(&var_4e8 + 0xe) = r8_22;
                int64_t rcx_95 = data_140021020;
                data_140021020 = var_4c8_1;
                var_4c8_1 = rcx_95;
                int64_t rcx_96 = data_140021028;
                data_140021028 = *(&var_4c8_1 + 8);
                *(&var_4c8_1 + 8) = rcx_96;
                int64_t rcx_97 = data_140021030;
                data_140021030 = var_4b8_1;
                var_4b8_1 = rcx_97;
                int64_t rcx_98 = data_140021038;
                data_140021038 = *(&var_4b8_1 + 8);
                *(&var_4b8_1 + 8) = rcx_98;
                int64_t rcx_99 = data_140021040;
                data_140021040 = var_4a8_1;
                int64_t var_4a8_2 = rcx_99;
                int64_t rcx_100 = data_140021048;
                data_140021048 = var_4a0_1;
                int64_t var_4a0_2 = rcx_100;
                int64_t rcx_101 = data_140021010;
                data_140021010 = var_4d8_1;
                var_4d8_1 = rcx_101;
                int64_t rcx_102 = data_140021018;
                data_140021018 = *(&var_4d8_1 + 8);
                *(&var_4d8_1 + 8) = rcx_102;
                int32_t rdx_65 = data_140021050;
                int32_t rax_93 = data_140021054;
                var_5a0 = data_140021058;
                *(&var_5a0 + 4) = data_14002105c;
                *data_140021050 = var_498_1;
                int32_t var_498_2 = rdx_65;
                int32_t var_494_1 = rax_93;
                int64_t var_490_2 = var_5a0;
                data_1400214b1 = 1;
                sub_14000da60();
                
                if (*(data_140021000 + 0xe) != 3)
                    _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
                
                sub_140013920(&text_1, 0x100, "TXT loaded successfully! Found %d flags", 
                    *data_140021000);
                MessageBoxA(hWnd, &text_1, "Success", MB_ICONASTERISK);
                sub_14000c610(&text_1, 0);
                
                if (var_5b0_1 > 0xf)
                {
                    void* rax_95 = var_5c8;
                    void* rcx_108;
                    
                    if (var_5b0_1 + 1 < 0x1000)
                        rcx_108 = rax_95;
                    else
                    {
                        rcx_108 = *(rax_95 - 8);
                        
                        if (rax_95 - rcx_108 - 8 > 0x1f)
                            trap(0xd);
                    }
                    
                    sub_140014cdc(rcx_108);
                }
                
                int64_t var_5b8_2 = 0;
                int64_t var_5b0_2 = 0xf;
                var_5c8 = 0;
                sub_140006350(&var_4e8);
            }
            else
                MessageBoxA(hWnd, "Failed to open file", "Error", MB_ICONHAND);
            
            *(&text + *(text + 4)) = &std::ifstream::`vftable';
            int64_t rcx_121 = *(text + 4);
            *((&var_470 + 4) + rcx_121) = rcx_121 - 0xb0;
            sub_140006580(&var_458);
            std::istream::~istream<char, struct std::char_traits<char> >();
            class std::basic_ios<unsigned short> var_3b8[0x3];
            result = std::ios::~ios<char, struct std::char_traits<char> >(&var_3b8);
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_7b8);
    return result;
}

int64_t sub_14000c610(int64_t arg1, char arg2)
{
    void var_4e8;
    int64_t result = __security_cookie ^ &var_4e8;
    int64_t result_1 = result;
    
    if (data_140021490)
    {
        SYSTEMTIME systemTime;
        GetLocalTime(&systemTime);
        char const* const rcx_1 = &data_1400177c1;
        int64_t var_4b8_1 = arg1;
        
        if (arg2)
            rcx_1 = "[ERROR] ";
        
        char const* const var_4c0_1 = rcx_1;
        uint32_t wSecond = systemTime.wSecond;
        char lParam[0x400];
        sscanf_s(&lParam, "[%02d:%02d:%02d] %s%s", systemTime.wHour);
        int64_t r8_2 = GetWindowTextLengthA(data_140021490);
        SendMessageA(data_140021490, 0xb1, r8_2, r8_2);
        SendMessageA(data_140021490, 0xc2, 0, &lParam);
        SendMessageA(data_140021490, 0xc2, 0, &data_140018618);
        SendMessageA(data_140021490, 0xb7, 0, 0);
        uint64_t r8_3 = data_1400214b4;
        
        if (!arg2)
        {
            r8_3 = r8_3 + 1;
            data_1400214b4 = r8_3;
        }
        else
            data_1400214b8 += 1;
        
        char string[0x40];
        sscanf_s(&string, "[+] Success: %d", r8_3);
        char string_1[0x40];
        sscanf_s(&string_1, "[!] Errors: %d", data_1400214b8);
        SetWindowTextA(data_1400214a8, &string);
        result = SetWindowTextA(data_1400214a0, &string_1);
    }
    
    __security_check_cookie(result_1 ^ &var_4e8);
    return result;
}

void* sub_14000c7a0(int64_t* arg1, int64_t arg2)
{
    if (*(arg1[2] + 0x10) <= 0)
        _wassert(u"shared_->refcount > 0", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\allocators.h", 
            0x142);
    
    if (arg2)
    {
        int64_t rsi_2 = (arg2 + 7) & 0xfffffffffffffff8;
        int64_t* rdx = *arg1[2];
        
        if (rdx[1] + rsi_2 <= *rdx)
            goto label_14000c85a;
        
        int64_t rdi_1 = *arg1;
        
        if (rdi_1 <= rsi_2)
            rdi_1 = rsi_2;
        
        if (!arg1[1])
        {
            int64_t rax_2 = operator new(1);
            void* rcx_2 = arg1[2];
            arg1[1] = rax_2;
            *(rcx_2 + 8) = rax_2;
        }
        
        if (rdi_1 != -0x18)
        {
            int64_t* rax_3 = malloc(rdi_1 + 0x18);
            
            if (rax_3)
            {
                *rax_3 = rdi_1;
                rax_3[1] = 0;
                rax_3[2] = *arg1[2];
                *arg1[2] = rax_3;
            label_14000c85a:
                void* rdx_2 = *arg1[2];
                int64_t rcx_6 = *(rdx_2 + 8);
                *(rdx_2 + 8) = rcx_6 + rsi_2;
                return rdx_2 + 0x18 + rcx_6;
            }
        }
    }
    
    return 0;
}

void* sub_14000c8a0(int64_t* arg1, char arg2)
{
    int64_t* rbx = *arg1;
    int64_t r8 = rbx[4];
    int64_t rdi = rbx[3];
    
    if (r8 - rdi < 1)
    {
        int64_t rcx = rbx[2];
        uint64_t _Size_1;
        
        if (rcx)
        {
            int64_t r8_1 = r8 - rcx;
            _Size_1 = ((r8_1 + 1) >> 1) + r8_1;
        }
        else if (*rbx != rcx)
        {
            _Size_1 = rbx[5];
            rcx = 0;
        }
        else
        {
            int64_t rax_2 = operator new(1);
            rcx = rbx[2];
            rdi = rbx[3];
            *rbx = rax_2;
            rbx[1] = rax_2;
            _Size_1 = rbx[5];
        }
        
        int64_t rdi_1 = rdi - rcx;
        uint64_t _Size = rdi_1 + 1;
        
        if (_Size_1 >= _Size)
            _Size = _Size_1;
        
        int64_t rax_5;
        
        if (_Size)
            rax_5 = realloc(rcx, _Size);
        else
        {
            free(rcx);
            rax_5 = 0;
        }
        
        rdi = rdi_1 + rax_5;
        rbx[2] = rax_5;
        rbx[3] = rdi;
        rbx[4] = rax_5 + _Size;
    }
    
    if (!rdi)
        _wassert(u"stackTop_", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x82);
    
    if (rbx[4] - rbx[3] < 1)
        _wassert(u"static_cast<std::ptrdiff_t>(sizeof(T) * count) <= (stackEnd_ - stackTop_)", 
            u"C:\Users\PC FACTOR BLACK\Desktop\vsss2w22\rapidjson\include\rapidjson\internal/stack.h", 
            0x83);
    
    char* rcx_1 = rbx[3];
    rbx[3] = &rcx_1[1];
    *rcx_1 = arg2;
    arg1[1] += 1;
    return &rcx_1[1];
}

uint64_t sub_14000c9d0(int64_t* arg1)
{
    uint64_t result = arg1[4];
    
    if (result < arg1[3])
    {
        arg1[4] = result + 1;
        return result + 1;
    }
    
    if (!arg1[7])
    {
        arg1[6] += arg1[5];
        result = fread(arg1[1], 1, arg1[2], *arg1);
        int64_t rdx_1 = arg1[1];
        arg1[5] = result;
        arg1[4] = rdx_1;
        arg1[3] = rdx_1 - 1 + result;
        
        if (result < arg1[2])
        {
            *(rdx_1 + result) = 0;
            arg1[3] += 1;
            arg1[7] = 1;
        }
    }
    
    return result;
}

int64_t sub_14000ca50()
{
    void var_528;
    int64_t rax_1 = __security_cookie ^ &var_528;
    int32_t result = SendMessageA(data_140021470, 0x100c, -1, 2);
    
    if (result >= 0)
    {
        int128_t lParam;
        __builtin_memset(&lParam, 0, 0x58);
        int128_t var_4b8;
        var_4b8 = 0x200;
        int128_t var_4c8;
        wchar16 wideCharStr[0x8];
        *(&var_4c8 + 8) = &wideCharStr;
        SendMessageW(data_140021470, 0x1073, result, &lParam);
        int32_t rax_2 =
            WideCharToMultiByte(0xfde9, 0, &wideCharStr, 0xffffffff, nullptr, 0, nullptr, nullptr);
        int64_t rdi_1 = rax_2;
        int64_t rax_3 = 0xf;
        int128_t var_478;
        int128_t var_458;
        int64_t var_440;
        
        if (rax_2 > 0)
        {
            var_478 = {0};
            uint64_t var_468_1 = 0;
            int64_t var_460_1 = 0xf;
            var_478 = 0;
            
            if (rdi_1 != 1)
            {
                int64_t* rcx_2 = &var_478;
                
                if (rdi_1 - 1 > 0xf)
                {
                    PSTR var_508_1;
                    var_508_1 = 0;
                    sub_1400053c0(rcx_2, rdi_1 - 1, 0, rdi_1 - 1, var_508_1);
                }
                else
                {
                    var_468_1 = rdi_1 - 1;
                    memset(rcx_2, 0, rdi_1 - 1);
                    *(&var_478 + rdi_1 - 1) = 0;
                }
            }
            else
            {
                var_468_1 = rdi_1 - 1;
                *(&var_478 + rdi_1 - 1) = (rdi_1 - 1);
            }
            
            int128_t* lpMultiByteStr = &var_478;
            
            if (var_460_1 > 0xf)
                lpMultiByteStr = var_478;
            
            WideCharToMultiByte(0xfde9, 0, &wideCharStr, 0xffffffff, lpMultiByteStr, rdi_1, 
                nullptr, nullptr);
            var_458 = var_478;
            uint128_t zmm1 = var_468_1;
            int64_t var_448;
            var_448 = zmm1;
            rax_3 = _mm_bsrli_si128(zmm1, 8);
        }
        else
        {
            var_458 = {0};
            int64_t var_448_1 = 0;
            var_440 = 0xf;
            var_458 = 0;
        }
        
        char* _Str;
        
        if (rax_3 <= 0xf)
            _Str = &var_458;
        else
        {
            _Str = var_458;
            
            if (!_Str)
                _wassert(u"str != 0", u".\rapidjson\include\rapidjson/document.h", 0x1a8);
        }
        
        int32_t rax_4 = strlen(_Str);
        var_478 = {0};
        *(&var_478 + 0xe) = 0x405;
        *(&var_478 + 8) = (*(&var_478 + 8) & 0xffff000000000000) | _Str;
        var_478 = rax_4;
        sub_140004780(&data_140021000, &var_478);
        result = sub_14000da60();
        
        if (var_440 > 0xf)
        {
            void* rax_5 = var_458;
            void* rcx_7;
            
            if (var_440 + 1 < 0x1000)
                rcx_7 = rax_5;
            else
            {
                rcx_7 = *(rax_5 - 8);
                
                if (rax_5 - rcx_7 - 8 > 0x1f)
                    trap(0xd);
            }
            
            result = sub_140014cdc(rcx_7);
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_528);
    return result;
}

enum MESSAGEBOX_RESULT sub_14000ccc0(HWND arg1)
{
    void var_3f8;
    int64_t rax_1 = __security_cookie ^ &var_3f8;
    enum MESSAGEBOX_RESULT result;
    
    if (!data_1400214b1 || *(data_140021000 + 0xe) != 3 || !*data_140021000)
        result = MessageBoxA(arg1, "No flags loaded to reset!", "Warning", MB_ICONEXCLAMATION);
    else
    {
        result = MessageBoxA(arg1, 
            "WARNING: This will reset all loaded flags to their default values.\n\nDefault values:\n- "
        "Boolean flags (FFlag) -> false\n- Integer flags (FInt/DFInt) -> 0\n- String ", 
            "Reset FastFlags - WARNING", 0x34);
        
        if (result == IDYES)
        {
            sub_140011f30();
            
            if ((data_1400218b8 - data_1400218b0) & 0xfffffffffffffff8)
            {
                sub_14000c610("=== RESETTING FLAGS TO DEFAULTS ===", 0);
                sub_14000a070();
                int32_t r14_1 = 0;
                int32_t var_3d4_1 = 0;
                int32_t var_3d8_1 = 0;
                
                if (*(data_140021000 + 0xe) != 3)
                    _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
                
                SendMessageA(data_140021498, 0x401, 0, *data_140021000 << 0x10);
                SendMessageA(data_140021498, 0x402, 0, 0);
                int32_t var_3d0_1 = 0;
                
                if (*(data_140021000 + 0xe) != 3)
                    _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fa);
                
                char* _Str_1 = *(data_140021000 + 8) & 0xffffffffffff;
                
                while (true)
                {
                    if (*(data_140021000 + 0xe) != 3)
                        _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                    
                    if (_Str_1 == (*data_140021000 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
                        break;
                    
                    if (!(*(_Str_1 + 0xe) & 0x400))
                        _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
                    
                    char* _Str;
                    
                    if (!(*(_Str_1 + 0xe) & 0x1000))
                        _Str = *(_Str_1 + 8) & 0xffffffffffff;
                    else
                        _Str = _Str_1;
                    
                    int128_t var_398;
                    __builtin_memset(&var_398, 0, 0x20);
                    sub_140004b90(&var_398, _Str, strlen(_Str));
                    char* buffer1_2;
                    sub_140010b70(&buffer1_2, &var_398);
                    int128_t var_3b8 = {0};
                    int64_t var_3a8_1 = 0;
                    int64_t var_3a0_1 = 0xf;
                    var_3b8 = 0;
                    char** buffer1_4 = &buffer1_2;
                    char* buffer1_1 = buffer1_2;
                    int64_t var_360;
                    int64_t r9_3 = var_360;
                    
                    if (r9_3 > 0xf)
                        buffer1_4 = buffer1_1;
                    
                    int64_t rcx_9 = -0x340d631b7bdddcdb;
                    void* rdx_3 = nullptr;
                    uint64_t count;
                    
                    if (count)
                    {
                        do
                        {
                            rcx_9 = (rcx_9 ^ *(rdx_3 + buffer1_4)) * 0x100000001b3;
                            rdx_3 += 1;
                        } while (rdx_3 < count);
                    }
                    
                    int64_t rcx_11 = rcx_9 & data_140021900;
                    int64_t rdx_4 = data_1400218e8;
                    void* const rsi_1 = *(rdx_4 + rcx_11 * 0x10 + 8);
                    int64_t rbx_2 = data_1400218d8;
                    
                    if (rsi_1 == rbx_2)
                    {
                    label_14000cff1:
                        rsi_1 = nullptr;
                    }
                    else
                    {
                        int64_t r15_1 = *(rdx_4 + rcx_11 * 0x10);
                        
                        while (true)
                        {
                            void** buffer2 = rsi_1 + 0x10;
                            int64_t rax_10 = buffer2[2];
                            
                            if (buffer2[3] > 0xf)
                                buffer2 = *buffer2;
                            
                            char* buffer1 = &buffer1_2;
                            
                            if (r9_3 > 0xf)
                                buffer1 = buffer1_1;
                            
                            if (count == rax_10)
                            {
                                if (!count)
                                    break;
                                
                                if (!memcmp(buffer1, buffer2, count))
                                    break;
                                
                                r9_3 = var_360;
                            }
                            
                            if (rsi_1 == r15_1)
                                goto label_14000cff1;
                            
                            rsi_1 = *(rsi_1 + 8);
                        }
                    }
                    
                    int64_t var_380;
                    
                    if (!rsi_1 || rsi_1 == rbx_2)
                    {
                        void* var_388;
                        void* rax_12 = var_388;
                        int128_t* rsi_2 = &var_398;
                        int128_t* rcx_14 = var_398;
                        int64_t rdx_6 = var_380;
                        
                        if (rdx_6 > 0xf)
                            rsi_2 = rcx_14;
                        
                        if (rax_12 < 5)
                            goto label_14000d088;
                        
                        uint8_t (* rbx_3)[0x20] = rax_12 + rsi_2;
                        uint8_t (* rax_13)[0x20] = j_sub_140014970(rsi_2, rbx_3, "FFlag", 5);
                        int64_t rdx_9;
                        char* rbx_6;
                        
                        if (rax_13 == rbx_3 || rax_13 - rsi_2 == -1)
                        {
                            rdx_6 = var_380;
                            rax_12 = var_388;
                            rcx_14 = var_398;
                        label_14000d088:
                            int128_t* rsi_3 = &var_398;
                            
                            if (rdx_6 > 0xf)
                                rsi_3 = rcx_14;
                            
                            if (rax_12 >= 6)
                            {
                                uint8_t (* rbx_4)[0x20] = rax_12 + rsi_3;
                                uint8_t (* rax_15)[0x20] =
                                    j_sub_140014970(rsi_3, rbx_4, "DFFlag", 6);
                                
                                if (rax_15 != rbx_4 && rax_15 - rsi_3 != -1)
                                    goto label_14000d0d1;
                                
                                rdx_6 = var_380;
                                rax_12 = var_388;
                                rcx_14 = var_398;
                            }
                            
                            int128_t* rsi_5 = &var_398;
                            
                            if (rdx_6 > 0xf)
                                rsi_5 = rcx_14;
                            
                            if (rax_12 < 4)
                                goto label_14000d226;
                            
                            uint8_t (* rbx_8)[0x20] = rax_12 + rsi_5;
                            uint8_t (* rax_22)[0x20] = j_sub_140014970(rsi_5, rbx_8, "FInt", 4);
                            uint64_t rax_27;
                            int64_t rax_28;
                            int64_t rsi_7;
                            int64_t r14_4;
                            bool cond:0_1;
                            
                            if (rax_22 == rbx_8 || rax_22 - rsi_5 == -1)
                            {
                                rdx_6 = var_380;
                                rax_12 = var_388;
                                rcx_14 = var_398;
                            label_14000d226:
                                int128_t* rsi_6 = &var_398;
                                
                                if (rdx_6 > 0xf)
                                    rsi_6 = rcx_14;
                                
                                if (rax_12 >= 5)
                                {
                                    uint8_t (* rbx_9)[0x20] = rax_12 + rsi_6;
                                    uint8_t (* rax_24)[0x20] =
                                        j_sub_140014970(rsi_6, rbx_9, "DFInt", 5);
                                    
                                    if (rax_24 != rbx_9 && rax_24 - rsi_6 != -1)
                                        goto label_14000d26f;
                                    
                                    rdx_6 = var_380;
                                    rax_12 = var_388;
                                    rcx_14 = var_398;
                                }
                                
                                int128_t* rsi_8 = &var_398;
                                
                                if (rdx_6 > 0xf)
                                    rsi_8 = rcx_14;
                                
                                if (rax_12 < 7)
                                    goto label_14000d38e;
                                
                                uint8_t (* rbx_11)[0x20] = rax_12 + rsi_8;
                                uint8_t (* rax_31)[0x20] =
                                    j_sub_140014970(rsi_8, rbx_11, "FString", 7);
                                
                                if (rax_31 == rbx_11 || rax_31 - rsi_8 == -1)
                                {
                                    rdx_6 = var_380;
                                    rax_12 = var_388;
                                    rcx_14 = var_398;
                                label_14000d38e:
                                    int128_t* rsi_9 = &var_398;
                                    
                                    if (rdx_6 > 0xf)
                                        rsi_9 = rcx_14;
                                    
                                    if (rax_12 < 8)
                                        goto label_14000d3f8;
                                    
                                    uint8_t (* rbx_12)[0x20] = rsi_9 + rax_12;
                                    uint8_t (* rax_33)[0x20] =
                                        j_sub_140014970(rsi_9, rbx_12, "DFString", 8);
                                    
                                    if (rax_33 != rbx_12 && rax_33 - rsi_9 != -1)
                                        goto label_14000d3cb;
                                    
                                    rdx_6 = var_380;
                                    rax_12 = var_388;
                                    rcx_14 = var_398;
                                label_14000d3f8:
                                    int128_t* rsi_10 = &var_398;
                                    
                                    if (rdx_6 > 0xf)
                                        rsi_10 = rcx_14;
                                    
                                    if (rax_12 < 4)
                                        goto label_14000d444;
                                    
                                    uint8_t (* rbx_13)[0x20] = rax_12 + rsi_10;
                                    uint8_t (* rax_36)[0x20] =
                                        j_sub_140014970(rsi_10, rbx_13, "FLog", 4);
                                    
                                    if (rax_36 != rbx_13 && rax_36 - rsi_10 != -1)
                                    {
                                    label_14000d481:
                                        rsi_7 = var_3a0_1;
                                        
                                        if (rsi_7 >= 1)
                                        {
                                            cond:0_1 = rsi_7 > 0xf;
                                            goto label_14000d4d7;
                                        }
                                        
                                        uint64_t rcx_33 = rsi_7 >> 1;
                                        
                                        if (rsi_7 <= 0x7fffffffffffffff - rcx_33)
                                        {
                                            rax_28 = rcx_33 + rsi_7;
                                            goto label_14000d2b1;
                                        }
                                        
                                        r14_4 = 0x7fffffffffffffff;
                                        rax_27 = -0x7fffffffffffffd9;
                                        goto label_14000d2e1;
                                    }
                                    
                                    rdx_6 = var_380;
                                    rax_12 = var_388;
                                    rcx_14 = var_398;
                                label_14000d444:
                                    int128_t* rsi_11 = &var_398;
                                    
                                    if (rdx_6 > 0xf)
                                        rsi_11 = rcx_14;
                                    
                                    uint8_t (* rax_38)[0x20];
                                    uint8_t (* rbx_14)[0x20];
                                    
                                    if (rax_12 >= 5)
                                    {
                                        rbx_14 = rax_12 + rsi_11;
                                        rax_38 = j_sub_140014970(rsi_11, rbx_14, "DFLog", 5);
                                    }
                                    
                                    if (rax_12 >= 5 && rax_38 != rbx_14 && rax_38 - rsi_11 != -1)
                                        goto label_14000d481;
                                    
                                    if (var_3a0_1 >= 1)
                                    {
                                        cond:0_1 = var_3a0_1 > 0xf;
                                        goto label_14000d4d7;
                                    }
                                    
                                    int64_t r14_5 = var_3a0_1;
                                    uint64_t rcx_36 = r14_5 >> 1;
                                    int64_t rsi_12;
                                    uint64_t rax_43;
                                    
                                    if (r14_5 <= 0x7fffffffffffffff - rcx_36)
                                    {
                                        int64_t rax_44 = rcx_36 + r14_5;
                                        rsi_12 = 0xf;
                                        
                                        if (rax_44 > 0xf)
                                            rsi_12 = rax_44;
                                        
                                        if (rsi_12 != -1)
                                        {
                                            if (rsi_12 + 1 >= 0x1000)
                                            {
                                                rax_43 = rsi_12 + 0x28;
                                                
                                                if (rax_43 > rsi_12 + 1)
                                                    goto label_14000d55f;
                                                
                                                stdext::threads::_Throw_lock_error();
                                                /* no return */
                                            }
                                            
                                            rbx_6 = operator new(rsi_12 + 1);
                                        }
                                        else
                                            rbx_6 = nullptr;
                                    }
                                    else
                                    {
                                        rsi_12 = 0x7fffffffffffffff;
                                        rax_43 = -0x7fffffffffffffd9;
                                    label_14000d55f:
                                        int64_t rax_45 = operator new(rax_43);
                                        
                                        if (!rax_45)
                                            trap(0xd);
                                        
                                        rbx_6 = (rax_45 + 0x27) & 0xffffffffffffffe0;
                                        *(rbx_6 - 8) = rax_45;
                                    }
                                    int64_t var_3a8_7 = 1;
                                    var_3a0_1 = rsi_12;
                                    *rbx_6 = 0x30;
                                    rbx_6[1] = 0;
                                    
                                    if (r14_5 > 0xf)
                                    {
                                        rdx_9 = r14_5 + 1;
                                        goto label_14000d5a8;
                                    }
                                    
                                    var_3b8 = rbx_6;
                                }
                                else
                                {
                                label_14000d3cb:
                                    int128_t* rax_35 = &var_3b8;
                                    
                                    if (var_3a0_1 > 0xf)
                                        rax_35 = var_3b8;
                                    
                                    int64_t var_3a8_5 = 0;
                                    *rax_35 = 0;
                                }
                            }
                            else
                            {
                            label_14000d26f:
                                rsi_7 = var_3a0_1;
                                
                                if (rsi_7 < 1)
                                {
                                    uint64_t rcx_25 = rsi_7 >> 1;
                                    
                                    if (rsi_7 <= 0x7fffffffffffffff - rcx_25)
                                    {
                                        rax_28 = rsi_7 + rcx_25;
                                    label_14000d2b1:
                                        r14_4 = 0xf;
                                        
                                        if (rax_28 > 0xf)
                                            r14_4 = rax_28;
                                        
                                        if (r14_4 == -1)
                                        {
                                            rbx_6 = nullptr;
                                            goto label_14000d305;
                                        }
                                        
                                        if (r14_4 + 1 < 0x1000)
                                        {
                                            rbx_6 = operator new(r14_4 + 1);
                                            goto label_14000d305;
                                        }
                                        
                                        rax_27 = r14_4 + 0x28;
                                        
                                        if (rax_27 > r14_4 + 1)
                                            goto label_14000d2e1;
                                        
                                        stdext::threads::_Throw_lock_error();
                                        /* no return */
                                    }
                                    
                                    r14_4 = 0x7fffffffffffffff;
                                    rax_27 = -0x7fffffffffffffd9;
                                label_14000d2e1:
                                    int64_t rax_29 = operator new(rax_27);
                                    
                                    if (!rax_29)
                                        trap(0xd);
                                    
                                    rbx_6 = (rax_29 + 0x27) & 0xffffffffffffffe0;
                                    *(rbx_6 - 8) = rax_29;
                                label_14000d305:
                                    int64_t var_3a8_4 = 1;
                                    var_3a0_1 = r14_4;
                                    *rbx_6 = 0x30;
                                    rbx_6[1] = 0;
                                    
                                    if (rsi_7 > 0xf)
                                    {
                                        rdx_9 = rsi_7 + 1;
                                        goto label_14000d5a8;
                                    }
                                    
                                    var_3b8 = rbx_6;
                                }
                                else
                                {
                                    cond:0_1 = rsi_7 > 0xf;
                                label_14000d4d7:
                                    int128_t* rcx_34 = &var_3b8;
                                    
                                    if (cond:0_1)
                                        rcx_34 = var_3b8;
                                    
                                    int64_t var_3a8_6 = 1;
                                    *rcx_34 = 0x30;
                                    *(rcx_34 + 1) = 0;
                                }
                            }
                        }
                        else
                        {
                        label_14000d0d1:
                            int64_t rsi_4 = var_3a0_1;
                            
                            if (rsi_4 < 5)
                            {
                                uint64_t rcx_19 = rsi_4 >> 1;
                                int64_t r14_3;
                                uint64_t rax_18;
                                
                                if (rsi_4 <= 0x7fffffffffffffff - rcx_19)
                                {
                                    int64_t rax_19 = rsi_4 + rcx_19;
                                    r14_3 = 0xf;
                                    
                                    if (rax_19 > 0xf)
                                        r14_3 = rax_19;
                                    
                                    if (r14_3 != -1)
                                    {
                                        if (r14_3 + 1 >= 0x1000)
                                        {
                                            rax_18 = r14_3 + 0x28;
                                            
                                            if (rax_18 > r14_3 + 1)
                                                goto label_14000d170;
                                            
                                            stdext::threads::_Throw_lock_error();
                                            /* no return */
                                        }
                                        
                                        rbx_6 = operator new(r14_3 + 1);
                                    }
                                    else
                                        rbx_6 = nullptr;
                                }
                                else
                                {
                                    r14_3 = 0x7fffffffffffffff;
                                    rax_18 = -0x7fffffffffffffd9;
                                label_14000d170:
                                    int64_t rax_20 = operator new(rax_18);
                                    
                                    if (!rax_20)
                                        trap(0xd);
                                    
                                    rbx_6 = (rax_20 + 0x27) & 0xffffffffffffffe0;
                                    *(rbx_6 - 8) = rax_20;
                                }
                                int64_t var_3a8_3 = 5;
                                var_3a0_1 = r14_3;
                                __builtin_strncpy(rbx_6, "false", 6);
                                
                                if (rsi_4 <= 0xf)
                                    var_3b8 = rbx_6;
                                else
                                {
                                    rdx_9 = rsi_4 + 1;
                                label_14000d5a8:
                                    void* rcx_41 = var_3b8;
                                    
                                    if (rdx_9 >= 0x1000)
                                    {
                                        void* rax_47 = *(rcx_41 - 8);
                                        
                                        if (rcx_41 - rax_47 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        rcx_41 = rax_47;
                                    }
                                    
                                    sub_140014cdc(rcx_41);
                                    var_3b8 = rbx_6;
                                }
                            }
                            else
                            {
                                int128_t* rbx_5 = &var_3b8;
                                
                                if (rsi_4 > 0xf)
                                    rbx_5 = var_3b8;
                                
                                int64_t var_3a8_2 = 5;
                                memmove(rbx_5, "false", 5);
                                *(rbx_5 + 5) = 0;
                            }
                        }
                    }
                    else
                    {
                        void** rdx_5 = rsi_1 + 0x30;
                        
                        if (&var_3b8 != rdx_5)
                        {
                            int64_t r8_3 = rdx_5[2];
                            
                            if (rdx_5[3] > 0xf)
                                rdx_5 = *rdx_5;
                            
                            sub_140004a20(&var_3b8, rdx_5, r8_3);
                        }
                    }
                    
                    int32_t r15_2 = 1;
                    int64_t r12_2 = data_1400218b8;
                    int64_t* r14_6 = data_1400218b0;
                    char* buffer1_3;
                    
                    if (r14_6 == r12_2)
                        buffer1_3 = buffer1_1;
                    else
                    {
                        do
                        {
                            HANDLE rsi_13 = *r14_6;
                            void* rax_48 = sub_1400110d0(rsi_13);
                            
                            if (rax_48)
                            {
                                int32_t var_3cc;
                                struct FVarDescriptor::FVarDescriptorBool::VTable** rax_49 =
                                    sub_1400112f0(rsi_13, rax_48, &buffer1_2, &var_3cc);
                                
                                if (rax_49)
                                {
                                    struct FVarDescriptor::FVarDescriptorBool::VTable* r9_5 =
                                        *rax_49;
                                    r9_5->_purecall(rax_49, rsi_13, &var_3b8, r9_5, var_3d8_1, 
                                        var_3d0_1, buffer1_1, arg1);
                                    /* no return */
                                }
                                
                                r15_2 = var_3cc;
                            }
                            else
                                r15_2 = 3;
                            
                            r14_6 = &r14_6[1];
                        } while (r14_6 != r12_2);
                        
                        buffer1_3 = buffer1_2;
                    }
                    
                    char var_258[0x200];
                    
                    if (r15_2)
                    {
                        var_3d8_1 += 1;
                        sub_1400089e0(r15_2);
                        int128_t* r8_7 = &var_398;
                        
                        if (var_380 > 0xf)
                            r8_7 = var_398;
                        
                        sscanf_s(&var_258, &data_140018d80, r8_7);
                        sub_14000c610(&var_258, 1);
                        r14_1 = var_3d4_1;
                    }
                    else
                    {
                        r14_1 = var_3d4_1 + 1;
                        var_3d4_1 = r14_1;
                        int128_t* r8_6 = &var_398;
                        
                        if (var_380 > 0xf)
                            r8_6 = var_398;
                        
                        sscanf_s(&var_258, "[+] Reset %s to %s", r8_6);
                        sub_14000c610(&var_258, 0);
                    }
                    int32_t rsi_15 = var_3d0_1 + 1;
                    var_3d0_1 = rsi_15;
                    SendMessageA(data_140021498, 0x402, rsi_15, 0);
                    
                    if (var_3a0_1 > 0xf)
                    {
                        void* rcx_51 = var_3b8;
                        
                        if (var_3a0_1 + 1 >= 0x1000)
                        {
                            void* rax_51 = *(rcx_51 - 8);
                            
                            if (rcx_51 - rax_51 - 8 > 0x1f)
                                trap(0xd);
                            
                            rcx_51 = rax_51;
                        }
                        
                        sub_140014cdc(rcx_51);
                    }
                    
                    int64_t var_3a8_8 = 0;
                    int64_t var_3a0_2 = 0xf;
                    var_3b8 = 0;
                    
                    if (var_360 > 0xf)
                    {
                        if (var_360 + 1 >= 0x1000)
                        {
                            char* buffer1_5 = *(buffer1_3 - 8);
                            
                            if (buffer1_3 - buffer1_5 - 8 > 0x1f)
                                trap(0xd);
                            
                            buffer1_3 = buffer1_5;
                        }
                        
                        sub_140014cdc(buffer1_3);
                    }
                    
                    if (var_380 > 0xf)
                    {
                        void* rcx_55 = var_398;
                        
                        if (var_380 + 1 >= 0x1000)
                        {
                            void* rax_52 = *(rcx_55 - 8);
                            
                            if (rcx_55 - rax_52 - 8 > 0x1f)
                                trap(0xd);
                            
                            rcx_55 = rax_52;
                        }
                        
                        sub_140014cdc(rcx_55);
                    }
                    
                    _Str_1 = &_Str_1[0x20];
                }
                
                sub_140010b10();
                SendMessageA(data_140021498, 0x402, 0, 0);
                char text[0x60];
                sscanf_s(&text, "Reset complete!\n\nSuccess: %d\nFailed: %d", r14_1);
                sub_14000c610(&text, 0);
                result = MessageBoxA(arg1, &text, "Reset Complete", MB_ICONASTERISK);
            }
            else
            {
                MessageBoxA(arg1, "No Roblox process found!\nMake sure Roblox is running.", 
                    "Error", MB_ICONHAND);
                result = sub_140010b10();
            }
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_3f8);
    return result;
}

uint64_t sub_14000d8d0(int32_t* arg1, int64_t* arg2, int64_t* arg3)
{
    if (arg2[1] <= 0xd)
    {
        *(arg1 + 0xe) = 0x1c05;
        *(arg1 + 0xd) = 0xd - arg2[1];
        memmove(arg1, *arg2, arg2[1]);
        uint64_t rax_1 = arg2[1];
        *(rax_1 + arg1) = 0;
        return rax_1;
    }
    
    *(arg1 + 0xe) = 0xc05;
    *arg1 = arg2[1];
    void* rax_3 = sub_14000c7a0(arg3, arg2[1] + 1);
    *(arg1 + 8) &= 0xffff000000000000;
    *(arg1 + 8) |= rax_3;
    memcpy(rax_3, *arg2, arg2[1]);
    uint64_t rax_4 = arg2[1];
    *(rax_4 + rax_3) = 0;
    return rax_4;
}

int64_t sub_14000d970()
{
    HWND hWnd = data_140021480;
    data_1400214b0 = 0;
    EnableWindow(hWnd, 1);
    /* tailcall */
    return EnableWindow(data_140021488, 0);
}

int128_t* sub_14000d9b0(void* arg1, int64_t arg2)
{
    int128_t* result = sub_140004550(arg1 + 0x20, 1);
    int16_t rcx_1 = 0x116;
    *result = {0};
    *result = arg2;
    *(result + 0xe) = 0x116;
    
    if (arg2 >= 0)
    {
        rcx_1 = 0x196;
        *(result + 0xe) = 0x196;
    }
    
    if (!(-0x100000000 & arg2))
    {
        rcx_1 |= 0x40;
        *(result + 0xe) = rcx_1;
    }
    
    if (!(arg2 & 0xffffffff80000000))
        *(result + 0xe) = rcx_1 | 0x20;
    
    result = 1;
    return result;
}

uint64_t* sub_14000da20(void* arg1, int32_t arg2)
{
    uint64_t rbx = arg2;
    uint64_t* result = sub_140004550(arg1 + 0x20, 1);
    int16_t rcx_1 = 0x1f6;
    
    if (rbx < 0)
        rcx_1 = 0x1d6;
    
    *result = {0};
    *(result + 0xe) = rcx_1;
    *result = rbx;
    result = 1;
    return result;
}

int64_t sub_14000da60()
{
    void var_3f8;
    int64_t rax_1 = __security_cookie ^ &var_3f8;
    SendMessageA(data_140021470, 0x1009, 0, 0);
    char (* lpString)[0x100];
    
    if (!data_1400214b1 || *(data_140021000 + 0xe) != 3)
        lpString = "No JSON loaded";
    else
    {
        int32_t wParam_1 = 0;
        char* _Str_1 = *(data_140021000 + 8) & 0xffffffffffff;
        uint64_t r9_5;
        
        while (true)
        {
            if (*(data_140021000 + 0xe) != 3)
                _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
            
            r9_5 = *data_140021000;
            
            if (_Str_1 == (r9_5 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
                break;
            
            int32_t lParam_1 = 1;
            int32_t wParam_2 = wParam_1;
            int32_t var_370;
            __builtin_memset(&var_370, 0, 0x50);
            
            if (!(*(_Str_1 + 0xe) & 0x400))
                _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
            
            char* _Str;
            
            if (!(*(_Str_1 + 0xe) & 0x1000))
                _Str = *(_Str_1 + 8) & 0xffffffffffff;
            else
                _Str = _Str_1;
            
            int128_t var_2f8;
            __builtin_memset(&var_2f8, 0, 0x20);
            sub_140004b90(&var_2f8, _Str, strlen(_Str));
            int128_t var_318 = {0};
            int64_t var_308_1 = 0;
            int64_t r8_2 = 0xf;
            int64_t var_300_1 = 0xf;
            var_318 = 0;
            int64_t var_2e8;
            
            if (var_2e8 < 0x10)
                goto label_14000dc74;
            
            if (var_2e8 > 0x7fffffffffffffff)
            {
                sub_140010920();
                /* no return */
            }
            
            int64_t rdi_3 = var_2e8 | 0xf;
            uint64_t rax_5;
            char* rax_6;
            
            if (rdi_3 <= 0x7fffffffffffffff)
            {
                if (rdi_3 < 0x16)
                    rdi_3 = 0x16;
                
                if (rdi_3 == -1)
                {
                    rax_6 = nullptr;
                    goto label_14000dc5e;
                }
                
                if (rdi_3 + 1 < 0x1000)
                {
                    rax_6 = operator new(rdi_3 + 1);
                    goto label_14000dc5e;
                }
                
                rax_5 = rdi_3 + 0x28;
                
                if (rax_5 > rdi_3 + 1)
                    goto label_14000dc3a;
                
                stdext::threads::_Throw_lock_error();
                /* no return */
            }
            
            rdi_3 = 0x7fffffffffffffff;
            rax_5 = -0x7fffffffffffffd9;
        label_14000dc3a:
            int64_t rax_7 = operator new(rax_5);
            
            if (rax_7)
            {
                rax_6 = (rax_7 + 0x27) & 0xffffffffffffffe0;
                *(rax_6 - 8) = rax_7;
            label_14000dc5e:
                var_300_1 = rdi_3;
                *rax_6 = var_318;
                var_318 = rax_6;
                var_308_1 = 0;
                r8_2 = var_300_1;
            label_14000dc74:
                int64_t rdi_4 = 0;
                int128_t* rsi_1 = var_2f8;
                int64_t var_2e0;
                
                if (var_2e8)
                {
                    do
                    {
                        int128_t* rax_9 = &var_2f8;
                        
                        if (var_2e0 > 0xf)
                            rax_9 = rsi_1;
                        
                        if (*(rax_9 + rdi_4) != 0x22)
                        {
                            int128_t* rax_10 = &var_2f8;
                            
                            if (var_2e0 > 0xf)
                                rax_10 = rsi_1;
                            
                            if (*(rax_10 + rdi_4) != 0x2c)
                            {
                                int128_t* rax_11 = &var_2f8;
                                
                                if (var_2e0 > 0xf)
                                    rax_11 = rsi_1;
                                
                                char r9_1 = *(rax_11 + rdi_4);
                                int64_t rcx_10 = var_308_1;
                                
                                if (rcx_10 >= r8_2)
                                    sub_140004f10(&var_318, 1, 0, r9_1);
                                else
                                {
                                    var_308_1 = rcx_10 + 1;
                                    int128_t* rax_13 = &var_318;
                                    
                                    if (r8_2 > 0xf)
                                        rax_13 = var_318;
                                    
                                    *(rax_13 + rcx_10) = r9_1;
                                    *(rax_13 + rcx_10 + 1) = 0;
                                }
                                
                                r8_2 = var_300_1;
                            }
                        }
                        
                        rdi_4 += 1;
                    } while (rdi_4 < var_2e8);
                }
                
                int128_t* rdx_2 = &var_318;
                
                if (r8_2 > 0xf)
                    rdx_2 = var_318;
                
                int128_t var_2b8;
                sub_14000ebe0(&var_2b8, rdx_2);
                int128_t* rax_14 = &var_2b8;
                int64_t var_2a0;
                
                if (var_2a0 > 7)
                    rax_14 = var_2b8;
                
                int128_t var_36c_1;
                *(&var_36c_1 + 0xc) = rax_14;
                SendMessageW(data_140021470, 0x104d, 0, &lParam_1);
                int16_t rax_15 = *(_Str_1 + 0x1e);
                int64_t var_278;
                char _Destination;
                
                if (!(0x400 & rax_15))
                {
                    if (rax_15 & 8)
                    {
                        if (!(_Str_1[0x1e] & 8))
                            _wassert(u"IsBool()", u".\rapidjson\include\rapidjson/document.h", 
                                0x498);
                        
                        char* _Source = "false";
                        
                        if (*(_Str_1 + 0x1e) == 0xa)
                            _Source = "true";
                        
                        strcpy(&_Destination, _Source);
                    }
                    else if (!(rax_15 & 0x20))
                        __builtin_strncpy(&_Destination, "unknown", 8);
                    else
                    {
                        if (!(_Str_1[0x1e] & 0x20))
                            _wassert(u"data_.f.flags & kIntFlag", 
                                u".\rapidjson\include\rapidjson/document.h", 0x719);
                        
                        sscanf_s(&_Destination, "%d", *(_Str_1 + 0x10));
                    }
                    
                    __builtin_strcpy(&var_278, "Unknown");
                }
                else
                {
                    char* _Source_1 = &_Str_1[0x10];
                    
                    if (!(*(_Source_1 + 0xe) & 0x400))
                        _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
                    
                    if (!(*(_Source_1 + 0xe) & 0x1000))
                        _Source_1 = *(_Source_1 + 8) & 0xffffffffffff;
                    
                    strncpy(&_Destination, _Source_1, 0xff);
                    char var_159_1 = 0;
                    char* rax_16 = &_Destination;
                    char* rdx_4 = &_Destination;
                    
                    for (char i = _Destination; i; i = *rax_16)
                    {
                        if (i != 0x22)
                        {
                            char rcx_15 = *rax_16;
                            
                            if (rcx_15 != 0x2c)
                            {
                                *rdx_4 = rcx_15;
                                rdx_4 = &rdx_4[1];
                            }
                        }
                        
                        rax_16 = &rax_16[1];
                    }
                    
                    *rdx_4 = 0;
                    __builtin_strncpy(&var_278, "String", 7);
                }
                
                int128_t lParam;
                __builtin_memset(&lParam, 0, 0x58);
                *(&lParam + 8) = 1;
                int128_t var_298;
                sub_14000ebe0(&var_298, &_Destination);
                int128_t* rax_17 = &var_298;
                int64_t var_280;
                
                if (var_280 > 7)
                    rax_17 = var_298;
                
                int128_t var_3c8_1;
                *(&var_3c8_1 + 8) = rax_17;
                int64_t wParam = wParam_1;
                SendMessageW(data_140021470, 0x1074, wParam, &lParam);
                *(&lParam + 8) = 2;
                int128_t var_2d8;
                sub_14000ebe0(&var_2d8, &var_278);
                int128_t* rax_18 = &var_2d8;
                int64_t var_2c0;
                
                if (var_2c0 > 7)
                    rax_18 = var_2d8;
                
                *(&var_3c8_1 + 8) = rax_18;
                SendMessageW(data_140021470, 0x1074, wParam, &lParam);
                
                if (var_2c0 > 7)
                {
                    void* rcx_22 = var_2d8;
                    
                    if ((var_2c0 << 1) + 2 >= 0x1000)
                    {
                        void* rax_19 = *(rcx_22 - 8);
                        
                        if (rcx_22 - rax_19 - 8 > 0x1f)
                            trap(0xd);
                        
                        rcx_22 = rax_19;
                    }
                    
                    sub_140014cdc(rcx_22);
                }
                
                int64_t var_2c8_1 = 0;
                var_2c0 = 7;
                var_2d8 = 0;
                
                if (var_280 > 7)
                {
                    void* rcx_25 = var_298;
                    
                    if ((var_280 << 1) + 2 >= 0x1000)
                    {
                        void* rax_20 = *(rcx_25 - 8);
                        
                        if (rcx_25 - rax_20 - 8 > 0x1f)
                            trap(0xd);
                        
                        rcx_25 = rax_20;
                    }
                    
                    sub_140014cdc(rcx_25);
                }
                
                if (var_2a0 <= 7)
                    goto label_14000e077;
                
                void* rcx_28 = var_2b8;
                
                if ((var_2a0 << 1) + 2 < 0x1000)
                    goto label_14000e072;
                
                void* rax_21 = *(rcx_28 - 8);
                
                if (rcx_28 - rax_21 - 8 <= 0x1f)
                {
                    rcx_28 = rax_21;
                label_14000e072:
                    sub_140014cdc(rcx_28);
                label_14000e077:
                    int64_t var_2a8_1 = 0;
                    var_2a0 = 7;
                    var_2b8 = 0;
                    
                    if (var_300_1 > 0xf)
                    {
                        void* rcx_31 = var_318;
                        
                        if (var_300_1 + 1 >= 0x1000)
                        {
                            void* rax_22 = *(rcx_31 - 8);
                            
                            if (rcx_31 - rax_22 - 8 > 0x1f)
                                trap(0xd);
                            
                            rcx_31 = rax_22;
                        }
                        
                        sub_140014cdc(rcx_31);
                    }
                    
                    int64_t var_308_2 = 0;
                    int64_t var_300_2 = 0xf;
                    var_318 = 0;
                    
                    if (var_2e0 > 0xf)
                    {
                        if (var_2e0 + 1 >= 0x1000)
                        {
                            int128_t* rax_23 = *(rsi_1 - 8);
                            
                            if (rsi_1 - rax_23 - 8 > 0x1f)
                                trap(0xd);
                            
                            rsi_1 = rax_23;
                        }
                        
                        sub_140014cdc(rsi_1);
                    }
                    
                    wParam_1 += 1;
                    _Str_1 = &_Str_1[0x20];
                    continue;
                }
            }
            
            trap(0xd);
        }
        
        if (*(data_140021000 + 0xe) != 3)
        {
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
            r9_5 = *data_140021000;
        }
        
        char var_158[0x100];
        sub_140013920(&var_158, 0x100, "Loaded %d FastFlags", r9_5);
        lpString = &var_158;
    }
    
    int64_t result = SetWindowTextA(data_140021478, lpString);
    __security_check_cookie(rax_1 ^ &var_3f8);
    return result;
}

int64_t sub_14000e1d0(char* arg1)
{
    void var_3d8;
    int64_t rax_1 = __security_cookie ^ &var_3d8;
    SendMessageA(data_140021470, 0x1009, 0, 0);
    char (* lpString)[0x100];
    
    if (!data_1400214b1 || *(data_140021000 + 0xe) != 3)
        lpString = "No JSON loaded";
    else
    {
        int32_t wParam_1 = 0;
        char* rbx_2 = *(data_140021000 + 8) & 0xffffffffffff;
        uint64_t r8_4;
        
        while (true)
        {
            if (*(data_140021000 + 0xe) != 3)
                _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4fd);
            
            r8_4 = *data_140021000;
            
            if (rbx_2 == (r8_4 << 5) + (*(data_140021000 + 8) & 0xffffffffffff))
                break;
            
            if (!(*(rbx_2 + 0xe) & 0x400))
                _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
            
            char* rdx_1;
            
            if (!(*(rbx_2 + 0xe) & 0x1000))
                rdx_1 = *(rbx_2 + 8) & 0xffffffffffff;
            else
                rdx_1 = rbx_2;
            
            int128_t var_2f8;
            sub_14000e950(&var_2f8, rdx_1);
            int128_t var_2d8 = {0};
            int64_t var_2c8_1 = 0;
            int64_t rdi_1 = 0xf;
            int64_t var_2c0_1 = 0xf;
            var_2d8 = 0;
            int64_t var_2e8;
            
            if (var_2e8 >= 0x10)
            {
                if (var_2e8 > 0x7fffffffffffffff)
                {
                    sub_140010920();
                    /* no return */
                }
                
                rdi_1 = var_2e8 | 0xf;
                char* rax_5;
                uint64_t rax_4;
                
                if (rdi_1 <= 0x7fffffffffffffff)
                {
                    if (rdi_1 < 0x16)
                        rdi_1 = 0x16;
                    
                    if (rdi_1 != -1)
                    {
                        if (rdi_1 + 1 >= 0x1000)
                        {
                            rax_4 = rdi_1 + 0x28;
                            
                            if (rax_4 > rdi_1 + 1)
                                goto label_14000e369;
                            
                            stdext::threads::_Throw_lock_error();
                            /* no return */
                        }
                        
                        rax_5 = operator new(rdi_1 + 1);
                    }
                    else
                        rax_5 = nullptr;
                }
                else
                {
                    rdi_1 = 0x7fffffffffffffff;
                    rax_4 = -0x7fffffffffffffd9;
                label_14000e369:
                    int64_t rax_6 = operator new(rax_4);
                    
                    if (!rax_6)
                        trap(0xd);
                    
                    rax_5 = (rax_6 + 0x27) & 0xffffffffffffffe0;
                    *(rax_5 - 8) = rax_6;
                }
                var_2c0_1 = rdi_1;
                *rax_5 = 0;
                var_2d8 = rax_5;
                var_2c8_1 = 0;
            }
            
            int64_t rsi_2 = 0;
            int64_t var_2e0;
            int64_t rdx_3 = var_2e0;
            int128_t* rax_8 = var_2f8;
            
            if (var_2e8 > 0)
            {
                do
                {
                    int128_t* rcx_8 = &var_2f8;
                    
                    if (rdx_3 > 0xf)
                        rcx_8 = rax_8;
                    
                    if (*(rcx_8 + rsi_2) != 0x22)
                    {
                        int128_t* rcx_9 = &var_2f8;
                        
                        if (rdx_3 > 0xf)
                            rcx_9 = rax_8;
                        
                        if (*(rcx_9 + rsi_2) != 0x2c)
                        {
                            int128_t* rcx_10 = &var_2f8;
                            
                            if (rdx_3 > 0xf)
                                rcx_10 = rax_8;
                            
                            char r9_1 = *(rcx_10 + rsi_2);
                            int64_t rcx_11 = var_2c8_1;
                            
                            if (rcx_11 >= rdi_1)
                                sub_140004f10(&var_2d8, 1, 0, r9_1);
                            else
                            {
                                var_2c8_1 = rcx_11 + 1;
                                int128_t* rax_10 = &var_2d8;
                                
                                if (rdi_1 > 0xf)
                                    rax_10 = var_2d8;
                                
                                *(rax_10 + rcx_11) = r9_1;
                                *(rax_10 + rcx_11 + 1) = 0;
                            }
                            
                            rdi_1 = var_2c0_1;
                            rax_8 = var_2f8;
                            rdx_3 = var_2e0;
                        }
                    }
                    
                    rsi_2 += 1;
                } while (rsi_2 < var_2e8);
            }
            
            var_2f8 = var_2d8;
            var_2e8 = var_2c8_1;
            
            if (rdx_3 <= 0xf)
                goto label_14000e489;
            
            int128_t* rcx_13;
            
            if (rdx_3 + 1 < 0x1000)
            {
                rcx_13 = rax_8;
            label_14000e484:
                sub_140014cdc(rcx_13);
            label_14000e489:
                int16_t rax_13 = *(rbx_2 + 0x1e);
                int64_t var_278;
                char i_1;
                
                if (!(0x400 & rax_13))
                {
                    if (rax_13 & 8)
                    {
                        if (!(rbx_2[0x1e] & 8))
                            _wassert(u"IsBool()", u".\rapidjson\include\rapidjson/document.h", 
                                0x498);
                        
                        char* _Source = "false";
                        
                        if (*(rbx_2 + 0x1e) == 0xa)
                            _Source = "true";
                        
                        strcpy(&i_1, _Source);
                    }
                    else if (!(rax_13 & 0x20))
                        __builtin_strncpy(&i_1, "unknown", 8);
                    else
                    {
                        if (!(rbx_2[0x1e] & 0x20))
                            _wassert(u"data_.f.flags & kIntFlag", 
                                u".\rapidjson\include\rapidjson/document.h", 0x719);
                        
                        sscanf_s(&i_1, "%d", *(rbx_2 + 0x10));
                    }
                    
                    __builtin_strcpy(&var_278, "Unknown");
                }
                else
                {
                    char* _Source_1 = &rbx_2[0x10];
                    
                    if (!(*(_Source_1 + 0xe) & 0x400))
                        _wassert(u"IsString()", u".\rapidjson\include\rapidjson/document.h", 0x73d);
                    
                    if (!(*(_Source_1 + 0xe) & 0x1000))
                        _Source_1 = *(_Source_1 + 8) & 0xffffffffffff;
                    
                    strncpy(&i_1, _Source_1, 0xff);
                    char var_159_1 = 0;
                    char* rax_14 = &i_1;
                    char* rdx_7 = &i_1;
                    
                    for (char i = i_1; i; i = *rax_14)
                    {
                        if (i != 0x22)
                        {
                            char rcx_15 = *rax_14;
                            
                            if (rcx_15 != 0x2c)
                            {
                                *rdx_7 = rcx_15;
                                rdx_7 = &rdx_7[1];
                            }
                        }
                        
                        rax_14 = &rax_14[1];
                    }
                    
                    *rdx_7 = 0;
                    __builtin_strncpy(&var_278, "String", 7);
                }
                
                if (arg1 && strlen(arg1))
                {
                    char* str1 = &var_2f8;
                    
                    if (var_2e0 > 0xf)
                        str1 = var_2f8;
                    
                    if (!strstr(str1, arg1) && !strstr(&i_1, arg1))
                        goto label_14000e862;
                }
                
                int32_t lParam_1 = 1;
                int32_t wParam_2 = wParam_1;
                int32_t var_350;
                __builtin_memset(&var_350, 0, 0x50);
                int128_t* rdx_10 = &var_2f8;
                
                if (var_2e0 > 0xf)
                    rdx_10 = var_2f8;
                
                int128_t var_2b8;
                sub_14000ebe0(&var_2b8, rdx_10);
                int128_t* rax_18 = &var_2b8;
                int64_t var_2a0;
                
                if (var_2a0 > 7)
                    rax_18 = var_2b8;
                
                int128_t var_34c_1;
                *(&var_34c_1 + 0xc) = rax_18;
                SendMessageW(data_140021470, 0x104d, 0, &lParam_1);
                int128_t lParam;
                __builtin_memset(&lParam, 0, 0x58);
                *(&lParam + 8) = 1;
                int128_t var_298;
                sub_14000ebe0(&var_298, &i_1);
                int128_t* rax_19 = &var_298;
                int64_t var_280;
                
                if (var_280 > 7)
                    rax_19 = var_298;
                
                int128_t var_3a8_1;
                *(&var_3a8_1 + 8) = rax_19;
                int64_t wParam = wParam_1;
                SendMessageW(data_140021470, 0x1074, wParam, &lParam);
                *(&lParam + 8) = 2;
                sub_14000ebe0(&var_2d8, &var_278);
                int128_t* rax_20 = &var_2d8;
                
                if (var_2c0_1 > 7)
                    rax_20 = var_2d8;
                
                *(&var_3a8_1 + 8) = rax_20;
                SendMessageW(data_140021470, 0x1074, wParam, &lParam);
                
                if (var_2c0_1 > 7)
                {
                    void* rcx_26 = var_2d8;
                    
                    if ((var_2c0_1 << 1) + 2 >= 0x1000)
                    {
                        void* rax_21 = *(rcx_26 - 8);
                        
                        if (rcx_26 - rax_21 - 8 > 0x1f)
                            trap(0xd);
                        
                        rcx_26 = rax_21;
                    }
                    
                    sub_140014cdc(rcx_26);
                }
                
                int64_t var_2c8_2 = 0;
                int64_t var_2c0_2 = 7;
                var_2d8 = 0;
                
                if (var_280 > 7)
                {
                    void* rcx_29 = var_298;
                    
                    if ((var_280 << 1) + 2 >= 0x1000)
                    {
                        void* rax_22 = *(rcx_29 - 8);
                        
                        if (rcx_29 - rax_22 - 8 > 0x1f)
                            trap(0xd);
                        
                        rcx_29 = rax_22;
                    }
                    
                    sub_140014cdc(rcx_29);
                }
                
                if (var_2a0 <= 7)
                    goto label_14000e846;
                
                void* rcx_32 = var_2b8;
                
                if ((var_2a0 << 1) + 2 < 0x1000)
                    goto label_14000e841;
                
                void* rax_23 = *(rcx_32 - 8);
                
                if (rcx_32 - rax_23 - 8 <= 0x1f)
                {
                    rcx_32 = rax_23;
                label_14000e841:
                    sub_140014cdc(rcx_32);
                label_14000e846:
                    wParam_1 += 1;
                    int64_t var_2a8_1 = 0;
                    var_2a0 = 7;
                    var_2b8 = 0;
                label_14000e862:
                    
                    if (var_2e0 > 0xf)
                    {
                        void* rcx_35 = var_2f8;
                        
                        if (var_2e0 + 1 >= 0x1000)
                        {
                            void* rax_24 = *(rcx_35 - 8);
                            
                            if (rcx_35 - rax_24 - 8 > 0x1f)
                                trap(0xd);
                            
                            rcx_35 = rax_24;
                        }
                        
                        sub_140014cdc(rcx_35);
                    }
                    
                    rbx_2 = &rbx_2[0x20];
                    continue;
                }
            }
            else
            {
                rcx_13 = *(rax_8 - 8);
                
                if (rax_8 - rcx_13 - 8 <= 0x1f)
                    goto label_14000e484;
            }
            trap(0xd);
        }
        
        if (*(data_140021000 + 0xe) != 3)
        {
            _wassert(u"IsObject()", u".\rapidjson\include\rapidjson/document.h", 0x4a7);
            r8_4 = *data_140021000;
        }
        
        char var_158[0x100];
        sscanf_s(&var_158, "Loaded %d FastFlags", r8_4);
        lpString = &var_158;
    }
    
    int64_t result = SetWindowTextA(data_140021478, lpString);
    __security_check_cookie(rax_1 ^ &var_3d8);
    return result;
}

int128_t* sub_14000e950(int128_t* arg1, char* arg2)
{
    void var_c8;
    int64_t rax_1 = __security_cookie ^ &var_c8;
    int128_t* var_80 = arg1;
    
    if (arg2)
    {
        int32_t cchWideChar = MultiByteToWideChar(0xfde9, 0, arg2, 0xffffffff, nullptr, 0);
        
        if (cchWideChar > 0)
        {
            int128_t var_78 = {0};
            int64_t var_68_1 = 0;
            int64_t var_60_1 = 7;
            var_78 = 0;
            int64_t rdx_1 = cchWideChar - 1;
            
            if (cchWideChar == 1)
            {
                int64_t var_68_2 = rdx_1;
                *(&var_78 + (rdx_1 << 1)) = 0;
            }
            else if (rdx_1 > 7)
            {
                wchar16* var_a8_1;
                var_a8_1 = 0;
                sub_140005210(&var_78, rdx_1, 0, rdx_1, var_a8_1);
            }
            else
            {
                int64_t var_68_3 = rdx_1;
                int64_t rdx_2 = rdx_1 * 2;
                __builtin_memset(&var_78, 0, rdx_2 >> 1 << 1);
                *(&var_78 + rdx_2) = 0;
            }
            
            wchar16* lpWideCharStr = &var_78;
            
            if (var_60_1 > 7)
                lpWideCharStr = var_78;
            
            MultiByteToWideChar(0xfde9, 0, arg2, 0xffffffff, lpWideCharStr, cchWideChar);
            int128_t* lpWideCharStr_1 = &var_78;
            
            if (var_60_1 > 7)
                lpWideCharStr_1 = var_78;
            
            int64_t rsi_1 = WideCharToMultiByte(0, 0, lpWideCharStr_1, 0xffffffff, nullptr, 0, 
                nullptr, nullptr);
            int128_t var_58 = {0};
            uint64_t var_48_1 = 0;
            int64_t var_40_1 = 0xf;
            var_58 = 0;
            
            if (rsi_1 != 1)
            {
                int64_t* rcx_5 = &var_58;
                
                if (rsi_1 - 1 > 0xf)
                {
                    PSTR var_a8_3;
                    var_a8_3 = 0;
                    sub_1400053c0(rcx_5, rsi_1 - 1, 0, rsi_1 - 1, var_a8_3);
                }
                else
                {
                    var_48_1 = rsi_1 - 1;
                    memset(rcx_5, 0, rsi_1 - 1);
                    *(&var_58 + rsi_1 - 1) = 0;
                }
            }
            else
            {
                var_48_1 = rsi_1 - 1;
                *(&var_58 + rsi_1 - 1) = (rsi_1 - 1);
            }
            
            int128_t* lpMultiByteStr = &var_58;
            
            if (var_40_1 > 0xf)
                lpMultiByteStr = var_58;
            
            wchar16* lpWideCharStr_2 = &var_78;
            
            if (var_60_1 > 7)
                lpWideCharStr_2 = var_78;
            
            WideCharToMultiByte(0, 0, lpWideCharStr_2, 0xffffffff, lpMultiByteStr, rsi_1, nullptr, 
                nullptr);
            *arg1 = var_58;
            arg1[1] = var_48_1;
            int64_t var_48_2 = 0;
            int64_t var_40_2 = 0xf;
            var_58 = 0;
            
            if (var_60_1 > 7)
            {
                void* rax_5 = var_78;
                void* rcx_6;
                
                if ((var_60_1 << 1) + 2 < 0x1000)
                    rcx_6 = rax_5;
                else
                {
                    rcx_6 = *(rax_5 - 8);
                    
                    if (rax_5 - rcx_6 - 8 > 0x1f)
                        trap(0xd);
                }
                
                sub_140014cdc(rcx_6);
            }
        }
        else
        {
            __builtin_memset(arg1, 0, 0x20);
            sub_140004b90(arg1, arg2, strlen(arg2));
        }
    }
    else
    {
        *arg1 = {0};
        arg1[1] = 0;
        *(arg1 + 0x18) = 0xf;
        *arg1 = 0;
    }
    
    __security_check_cookie(rax_1 ^ &var_c8);
    return arg1;
}

int128_t* sub_14000ebe0(int128_t* arg1, uint8_t* arg2)
{
    void var_88;
    int64_t rax_1 = __security_cookie ^ &var_88;
    int128_t* var_50 = arg1;
    
    if (arg2)
    {
        int32_t cchWideChar = MultiByteToWideChar(0xfde9, 0, arg2, 0xffffffff, nullptr, 0);
        
        if (cchWideChar > 0)
        {
            int128_t var_48 = {0};
            int64_t var_38_1 = 0;
            int64_t var_30_1 = 7;
            var_48 = 0;
            int64_t rdx = cchWideChar - 1;
            
            if (cchWideChar == 1)
            {
                var_38_1 = rdx;
                *(&var_48 + (rdx << 1)) = 0;
            }
            else if (rdx > 7)
            {
                wchar16* var_68_1;
                var_68_1 = 0;
                sub_140005210(&var_48, rdx, 0, rdx, var_68_1);
            }
            else
            {
                var_38_1 = rdx;
                int64_t rdx_1 = rdx * 2;
                __builtin_memset(&var_48, 0, rdx_1 >> 1 << 1);
                *(&var_48 + rdx_1) = 0;
            }
            
            int128_t* lpWideCharStr = &var_48;
            
            if (var_30_1 > 7)
                lpWideCharStr = var_48;
            
            MultiByteToWideChar(0xfde9, 0, arg2, 0xffffffff, lpWideCharStr, cchWideChar);
            *arg1 = var_48;
            arg1[1] = var_38_1;
        }
        else
        {
            *arg1 = {0};
            arg1[1] = 0;
            *(arg1 + 0x18) = 7;
            *arg1 = 0;
        }
    }
    else
    {
        *arg1 = {0};
        arg1[1] = 0;
        *(arg1 + 0x18) = 7;
        *arg1 = 0;
    }
    
    __security_check_cookie(rax_1 ^ &var_88);
    return arg1;
}

LRESULT sub_14000ed50(HWND arg1, uint32_t arg2, WPARAM arg3, LPARAM arg4)
{
    void var_318;
    int64_t rax_1 = __security_cookie ^ &var_318;
    LRESULT result;
    TEB* gsbase;
    
    if (arg2 > 0x133)
    {
        if (arg2 == 0x134)
        {
            SetTextColor(arg3, 0xffffff);
            SetBkColor(arg3, 0x302d2d);
            
            if (data_140021930
                > *(0x18 + *(gsbase->ThreadLocalStoragePointer + (data_1400219b0 << 3))))
            {
                sub_140014f90(&data_140021930);
                
                if (data_140021930 == 0xffffffff)
                {
                    data_140021928 = CreateSolidBrush(0x302d2d);
                    _Init_thread_footer(&data_140021930);
                }
            }
            
            result = data_140021928;
        }
        else if (arg2 == 0x138)
        {
            SetTextColor(arg3, 0xffffff);
            SetBkColor(arg3, 0x202020);
            result = GetStockObject(HOLLOW_BRUSH);
        }
        else
        {
            if (arg2 == 0x8001 && data_1400214b2 && arg4 - 0x202 <= 1)
            {
                Shell_NotifyIconW(NIM_DELETE, &data_1400214e0);
                data_1400214b2 = 0;
                ShowWindow(arg1, SW_SHOW);
                SetForegroundWindow(arg1);
            }
            
            result = DefWindowProcA(arg1, arg2, arg3, arg4);
        }
    }
    else if (arg2 == 0x133)
    {
        SetTextColor(arg3, 0xffffff);
        SetBkColor(arg3, 0x302d2d);
        
        if (data_140021920 > *(0x18 + *(gsbase->ThreadLocalStoragePointer + (data_1400219b0 << 3))))
            sub_140014f90(&data_140021920);
        
        if (data_140021920 <= *(0x18 + *(gsbase->ThreadLocalStoragePointer + (data_1400219b0 << 3)))
                || data_140021920 != 0xffffffff)
            result = data_140021918;
        else
        {
            data_140021918 = CreateSolidBrush(0x302d2d);
            _Init_thread_footer(&data_140021920);
            result = data_140021918;
        }
    }
    else
    {
        char* lParam;
        
        if (arg2 == 1)
        {
            data_140021480 = CreateWindowExA(WS_EX_LEFT, "BUTTON", "[>>] Start Watching", 
                0x50000000, 0x14, 0x14, 0x8c, 0x23, arg1, 0x3ea, nullptr, 0);
            data_140021488 = CreateWindowExA(WS_EX_LEFT, "BUTTON", "[X] Stop", 0x58000000, 0xaa, 
                0x14, 0x50, 0x23, arg1, 0x3eb, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[...] Load JSON", 0x50000000, 0x104, 0x14, 0x78, 
                0x23, arg1, 0x3e9, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[!] Inject Once", 0x50000000, 0x186, 0x14, 0x78, 
                0x23, arg1, 0x3f2, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[R] Reset Flags", 0x50000000, 0x208, 0x14, 0x78, 
                0x23, arg1, 0x3f0, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[CA] Clear All", 0x50000000, 0x28a, 0x14, 0x78, 
                0x23, arg1, 0x3fe, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[_] Minimize", 0x50000000, 0x30c, 0x14, 0x78, 
                0x23, arg1, 0x3ff, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[C] Clear Log", 0x50000000, 0x14, 0x41, 0x64, 
                0x1e, arg1, 0x3ef, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[S] Save Log", 0x50000000, 0x82, 0x41, 0x64, 
                0x1e, arg1, 0x3f1, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[E] Export JSON", 0x50000000, 0xf0, 0x41, 0x78, 
                0x1e, arg1, 0x3f3, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "[?] About", 0x50000000, 0x172, 0x41, 0x50, 0x1e, 
                arg1, 0x3f4, nullptr, 0);
            data_140021498 = CreateWindowExA(WS_EX_LEFT, "msctls_progress32", &data_1400177c1, 
                0x50000000, 0x1cc, 0x41, 0xb4, 0x1e, arg1, 0x3f5, nullptr, 0);
            data_1400214a8 = CreateWindowExA(WS_EX_LEFT, "STATIC", "[+] Success: 0", 0x50000000, 
                0x2e4, 0x163, 0xa0, 0x14, arg1, 0x3f7, nullptr, 0);
            data_1400214a0 = CreateWindowExA(WS_EX_LEFT, "STATIC", "[!] Errors: 0", 0x50000000, 
                0x2e4, 0x177, 0xa0, 0x14, arg1, 0x3f6, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "STATIC", "[*] FastFlags:", 0x50000000, 0x14, 0x69, 0x64, 
                0x14, arg1, nullptr, nullptr, 0);
            HWND hWnd = CreateWindowExW(WS_EX_LEFT, u"SysListView32", &data_140019390, 0x50800001, 
                0x14, 0x7d, 0x474, 0xdc, arg1, 0x3ec, GetModuleHandleA(nullptr), 0);
            data_140021470 = hWnd;
            SendMessageA(hWnd, 0x1036, 0, 0x21);
            lParam = 6;
            int64_t var_290_1 = 0x12c;
            int128_t var_280_1;
            __builtin_memset(&var_280_1, 0, 0x20);
            wchar16 const* const var_288_1 = u"Flag Name";
            SendMessageW(data_140021470, 0x1061, 0, &lParam);
            var_290_1 = 0xc8;
            wchar16 const* const var_288_2 = u"Value";
            SendMessageW(data_140021470, 0x1061, 0, &lParam);
            var_290_1 = 0x64;
            wchar16 const* const var_288_3 = u"Type";
            SendMessageW(data_140021470, 0x1061, 0, &lParam);
            int64_t lpParam = 0;
            HINSTANCE hInstance = nullptr;
            HMENU hMenu;
            __builtin_memset(&hMenu, 0, 0x18);
            CreateWindowExA(WS_EX_LEFT, "STATIC", &data_1400193f0, 0x50000000, 0x14, 0x163, 0xc8, 
                0x14, arg1, hMenu, hInstance, lpParam);
            HINSTANCE hInstance_1;
            int64_t lpParam_1;
            data_140021490 = CreateWindowExA(WS_EX_LEFT, "EDIT", &data_1400177c1, 0x50a00844, 0x14, 
                0x177, 0x474, 0xa0, arg1, 0x3ee, hInstance_1, lpParam_1);
            data_140021478 = CreateWindowExA(WS_EX_LEFT, "STATIC", 
                "[*] Enhanced FastFlag Injector Ready - Load a JSON file to begin", 0x50000000, 
                0x14, 0x221, 0x474, 0x19, arg1, 0x3ed, nullptr, 0);
            sub_14000c610("[*] Enhanced FastFlag Injector v2.1 started", 0);
            sub_14000c610(
                "[*] Features: FFlag, FInt, FString, FLog support with enhanced error reporting", 
                0);
            sub_14000c610("[*] Load a JSON file and click 'Start Watching' or 'Inject Once'", 0);
            data_1400214c0 = CreateWindowExA(WS_EX_LEFT, "EDIT", &data_1400177c1, 0x50800080, 
                0x384, 0x4b, 0xc8, 0x18, arg1, 0x3f8, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "Search", 0x50000000, 0x456, 0x4b, 0x5a, 0x18, 
                arg1, 0x3f9, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", "Remove", 0x50000000, 0x38e, 0x14, 0x78, 0x23, 
                arg1, 0x3fd, nullptr, 0);
            HMENU hMenu_1;
            __builtin_memset(&hMenu_1, 0, 0x18);
            HINSTANCE hInstance_2;
            int64_t lpParam_2;
            CreateWindowExA(WS_EX_LEFT, "STATIC", "Add Flag:", 0x50000000, 0xe6, 0x163, 0x46, 0x14, 
                arg1, hMenu_1, hInstance_2, lpParam_2);
            data_1400214c8 = CreateWindowExA(WS_EX_LEFT, "EDIT", &data_1400177c1, 0x50800080, 
                0x12c, 0x163, 0xb4, 0x16, arg1, 0x3fa, nullptr, 0);
            data_1400214d0 = CreateWindowExA(WS_EX_LEFT, "EDIT", &data_1400177c1, 0x50800080, 
                0x1ea, 0x163, 0xb4, 0x16, arg1, 0x3fb, nullptr, 0);
            CreateWindowExA(WS_EX_LEFT, "BUTTON", &data_140019554, 0x50000000, 0x2a8, 0x161, 0x50, 
                0x1a, arg1, 0x3fc, nullptr, 0);
            result = DefWindowProcA(arg1, arg2, arg3, arg4);
        }
        else if (arg2 == 2)
        {
            if (data_1400214b2)
            {
                Shell_NotifyIconW(NIM_DELETE, &data_1400214e0);
                data_1400214b2 = 0;
            }
            
            sub_14000d970();
            PostQuitMessage(0);
            result = DefWindowProcA(arg1, arg2, arg3, arg4);
        }
        else
        {
            char* var_2b8;
            
            if (arg2 == 0x14)
            {
                GetClientRect(arg1, &var_2b8);
                HBRUSH rax_22 = CreateSolidBrush(0x202020);
                FillRect(arg3, &var_2b8, rax_22);
                DeleteObject(rax_22);
                result = 1;
            }
            else
            {
                int128_t var_258;
                int128_t var_158;
                
                if (arg2 == 0x111 && arg3 - 0x3e9 <= 0x16)
                    switch (arg3)
                    {
                        case 0x3e9:
                        {
                            sub_14000ab40(arg1);
                            break;
                        }
                        case 0x3ea:
                        {
                            if (!data_1400214b1 || *(data_140021000 + 0xe) != 3 || !*data_140021000)
                                MessageBoxA(arg1, "Load a JSON file first!", "Warning", 
                                    MB_ICONEXCLAMATION);
                            else if (!data_1400214b0)
                            {
                                data_1400214b0 = 1;
                                EnableWindow(data_140021480, 0);
                                EnableWindow(data_140021488, 1);
                                int32_t lpThreadId;
                                lpThreadId = 0;
                                CreateThread(nullptr, 0, sub_140009500, nullptr, 
                                    THREAD_CREATE_RUN_IMMEDIATELY, lpThreadId);
                            }
                            break;
                        }
                        case 0x3eb:
                        {
                            sub_14000d970();
                            break;
                        }
                        case 0x3ef:
                        {
                            SetWindowTextA(data_140021490, &data_1400177c1);
                            data_1400214b4 = 0;
                            data_1400214b8 = 0;
                            SetWindowTextA(data_1400214a8, "[+] Success: 0");
                            SetWindowTextA(data_1400214a0, "[!] Errors: 0");
                            break;
                        }
                        case 0x3f0:
                        {
                            sub_14000ccc0(arg1);
                            break;
                        }
                        case 0x3f1:
                        {
                            __builtin_memset(&var_258, 0, 0x98);
                            __builtin_strcpy(&var_158, "injection_log.txt");
                            void var_146;
                            memset(&var_146, 0, 0xf2);
                            var_258 = 0x98;
                            *(&var_258 + 8) = arg1;
                            int128_t var_228;
                            var_228 = &var_158;
                            *(&var_228 + 8) = 0x104;
                            int128_t var_248;
                            *(&var_248 + 8) = "Text Files";
                            int128_t var_238;
                            *(&var_238 + 0xc) = 1;
                            int128_t var_1f8;
                            var_1f8 = 0x802;
                            
                            if (GetSaveFileNameA(&var_258))
                            {
                                int32_t nMaxCount = GetWindowTextLengthA(data_140021490) + 1;
                                char* lpString = malloc(nMaxCount);
                                GetWindowTextA(data_140021490, lpString, nMaxCount);
                                var_2b8 = nullptr;
                                int64_t r8_2 = fopen_s(&var_2b8, &var_158, "w");
                                char* rcx_21 = var_2b8;
                                PSTR lpText;
                                PSTR lpCaption;
                                enum MESSAGEBOX_STYLE uType;
                                
                                if (!rcx_21)
                                {
                                    uType = MB_ICONHAND;
                                    lpCaption = "Error";
                                    lpText = "Failed to save log file!";
                                }
                                else
                                {
                                    sub_140013870(rcx_21, lpString, r8_2);
                                    fclose(var_2b8);
                                    uType = MB_ICONASTERISK;
                                    lpCaption = "Success";
                                    lpText = "Log saved successfully!";
                                }
                                
                                MessageBoxA(arg1, lpText, lpCaption, uType);
                                free(lpString);
                            }
                            break;
                        }
                        case 0x3f2:
                        {
                            sub_140008cd0(arg1);
                            break;
                        }
                        case 0x3f3:
                        {
                            sub_1400081a0(arg1);
                            break;
                        }
                        case 0x3f4:
                        {
                            MessageBoxA(arg1, "Enhanced FastFlag Injector v2.1\n\nFeatures:\n", 
                                "About Enhanced FastFlag Injector", MB_ICONASTERISK);
                            break;
                        }
                        case 0x3f9:
                        {
                            GetWindowTextA(data_1400214c0, &var_158, 0x100);
                            sub_14000e1d0(&var_158);
                            break;
                        }
                        case 0x3fc:
                        {
                            GetWindowTextA(data_1400214c8, &var_258, 0x100);
                            GetWindowTextA(data_1400214d0, &var_158, 0x100);
                            
                            if (strlen(&var_258))
                            {
                                __builtin_memset(&lParam, 0, 0x20);
                                sub_140004b90(&lParam, &var_158, strlen(&var_158));
                                __builtin_memset(&var_2b8, 0, 0x20);
                                sub_140004b90(&var_2b8, &var_258, strlen(&var_258));
                                sub_140006960(&var_2b8, &lParam);
                                int64_t var_2a0;
                                
                                if (var_2a0 > 0xf)
                                {
                                    char* rax_17 = var_2b8;
                                    char* rcx_37;
                                    
                                    if (var_2a0 + 1 < 0x1000)
                                        rcx_37 = rax_17;
                                    else
                                    {
                                        rcx_37 = *(rax_17 - 8);
                                        
                                        if (rax_17 - rcx_37 - 8 > 0x1f)
                                            trap(0xd);
                                    }
                                    
                                    sub_140014cdc(rcx_37);
                                }
                                
                                int64_t var_2a8_1 = 0;
                                int64_t var_2a0_1 = 0xf;
                                var_2b8 = 0;
                                int64_t var_280;
                                
                                if (var_280 <= 0xf)
                                    sub_14000da60();
                                else
                                {
                                    char* lParam_1 = lParam;
                                    
                                    if (var_280 + 1 < 0x1000)
                                    {
                                        sub_140014cdc(lParam_1);
                                        sub_14000da60();
                                    }
                                    else
                                    {
                                        int64_t rcx_39 = *(lParam_1 - 8);
                                        
                                        if (lParam_1 - rcx_39 - 8 > 0x1f)
                                            trap(0xd);
                                        
                                        sub_140014cdc(rcx_39);
                                        sub_14000da60();
                                    }
                                }
                            }
                            break;
                        }
                        case 0x3fd:
                        {
                            sub_14000ca50();
                            break;
                        }
                        case 0x3fe:
                        {
                            if (data_1400214b1)
                            {
                                int16_t rdx = *(data_140021000 + 0xe);
                                
                                if (rdx == 3)
                                {
                                    int64_t r8 = *(data_140021000 + 8);
                                    int64_t rbx_2 = r8 & 0xffffffffffff;
                                    
                                    while (true)
                                    {
                                        if (rdx != 3)
                                        {
                                            _wassert(u"IsObject()", 
                                                u".\rapidjson\include\rapidjson/document.h", 0x4fd);
                                            rdx = *(data_140021000 + 0xe);
                                            r8 = *(data_140021000 + 8);
                                        }
                                        
                                        if (rbx_2 == (*data_140021000 << 5) + (r8 & 0xffffffffffff))
                                            break;
                                        
                                        rbx_2 += 0x20;
                                    }
                                    
                                    *data_140021000 = 0;
                                    sub_14000da60();
                                    sub_14000c610("All flags cleared", 0);
                                }
                            }
                            break;
                        }
                        case 0x3ff:
                        {
                            if (!data_1400214b2)
                            {
                                data_1400214e4 = 0;
                                memset(&data_1400214fc, 0, 0x3b4);
                                data_1400214e0 = 0x3d0;
                                data_1400214e8 = arg1;
                                data_1400214f0 = 1;
                                data_1400214f4 = 7;
                                data_1400214f8 = 0x8001;
                                data_140021500 = LoadIconA(nullptr, 0x7f00);
                                wcscpy_s(&data_140021508, 0x80, u"FastFlag Injector");
                                Shell_NotifyIconW(NIM_ADD, &data_1400214e0);
                                data_1400214b2 = 1;
                            }
                            
                            ShowWindow(arg1, SW_HIDE);
                            break;
                        }
                    }
                result = DefWindowProcA(arg1, arg2, arg3, arg4);
            }
        }
    }
    __security_check_cookie(rax_1 ^ &var_318);
    return result;
}

void* sub_14000ffb0(int64_t* arg1, int64_t arg2, int64_t arg3)
{
    int64_t arg_18 = arg3;
    int64_t rcx = arg1[1];
    int64_t* r9 = *arg1;
    
    if ((rcx - r9) >> 3 >= arg2)
        return sub_140005a10(r9, rcx, &arg_18);
    
    if (arg2 <= 0x1fffffffffffffff)
    {
        int64_t rsi_1 = arg2 << 3;
        int64_t* i;
        
        if (!rsi_1)
        {
            i = nullptr;
        label_140010047:
            void* rax_5 = *arg1;
            int64_t rcx_5 = (arg1[2] - rax_5) >> 3;
            
            if (!rcx_5)
                goto label_140010091;
            
            void* rcx_6;
            
            if (rcx_5 << 3 >= 0x1000)
            {
                rcx_6 = *(rax_5 - 8);
                
                if (rax_5 - rcx_6 - 8 <= 0x1f)
                    goto label_14001008c;
                
                trap(0xd);
            }
            
            rcx_6 = rax_5;
        label_14001008c:
            sub_140014cdc(rcx_6);
        label_140010091:
            void* result = &i[arg2];
            *arg1 = i;
            arg1[1] = result;
            arg1[2] = result;
            
            for (; i != result; i = &i[1])
                *i = arg3;
            
            return result;
        }
        
        if (rsi_1 < 0x1000)
        {
            i = operator new(rsi_1);
            goto label_140010047;
        }
        
        if (rsi_1 + 0x27 > rsi_1)
        {
            int64_t rax_3 = operator new(rsi_1 + 0x27);
            
            if (!rax_3)
                trap(0xd);
            
            i = (rax_3 + 0x27) & 0xffffffffffffffe0;
            i[-1] = rax_3;
            goto label_140010047;
        }
    }
    
    stdext::threads::_Throw_lock_error();
    /* no return */
}

uint64_t sub_140010100(int64_t* arg1)
{
    void var_68;
    int64_t _Last2 = __security_cookie ^ &var_68;
    
    if (!arg1[0xd] || !*(arg1 + 0x71))
    {
        int64_t rax_1;
        rax_1 = 1;
        __security_check_cookie(_Last2 ^ &var_68);
        return rax_1;
    }
    
    uint64_t rax_3;
    
    if ((*(*arg1 + 0x18))(arg1, 0xffffffff) == 0xffffffff)
        rax_3 = 0;
    else
    {
        char* _Mid2;
        char var_30[0x20];
        int32_t rax_4 = std::codecvt<char, char, struct _Mbstatet>::unshift(arg1[0xd], arg1 + 0x74, 
            &var_30, &_Last2, &_Mid2);
        
        if (!rax_4)
        {
            *(arg1 + 0x71) = 0;
        label_140010198:
            char* _Mid2_1 = _Mid2;
            uint64_t _ElementCount = _Mid2_1 - &var_30;
            
            if (_Mid2_1 == &var_30)
                rax_3 = !*(arg1 + 0x71);
            else if (_ElementCount != fwrite(&var_30, 1, _ElementCount, arg1[0x10]))
                rax_3 = 0;
            else
                rax_3 = !*(arg1 + 0x71);
        }
        else
        {
            if (rax_4 == 1)
                goto label_140010198;
            
            if (rax_4 != 3)
                rax_3 = 0;
            else
            {
                *(arg1 + 0x71) = 0;
                rax_3 = 1;
            }
        }
    }
    
    __security_check_cookie(_Last2 ^ &var_68);
    return rax_3;
}

int64_t sub_1400101f0(void* arg1, int64_t arg2)
{
    void* r13 = arg1;
    uint64_t rflags;
    char rcx;
    rcx = _bit_scan_reverse(0xfffffffffffffff);
    
    if (arg2 > 1 << rcx)
    {
        std::_Xlength_error("invalid hash bucket count");
        /* no return */
    }
    
    int64_t rbp = *(r13 + 8);
    uint64_t rflags_1;
    char rcx_1;
    rcx_1 = _bit_scan_reverse((arg2 - 1) | 1);
    int64_t rbx = 1 << (rcx_1 + 1);
    int64_t* r12 = r13 + 0x18;
    sub_14000ffb0(r12, rbx * 2, rbp);
    *(r13 + 0x38) = rbx;
    int64_t result = rbx - 1;
    *(r13 + 0x30) = result;
    int64_t* rdi_1 = **(r13 + 8);
    int64_t* rsi = rdi_1;
    
    if (rdi_1 != rbp)
    {
        do
        {
            int64_t r9_1 = rdi_1[5];
            void* r8_1 = &rdi_1[2];
            rsi = *rsi;
            uint64_t count = rdi_1[4];
            
            if (r9_1 > 0xf)
                r8_1 = rdi_1[2];
            
            int64_t rdx_1 = 0;
            int64_t rcx_4 = -0x340d631b7bdddcdb;
            
            if (count)
            {
                do
                {
                    uint64_t rax_3 = *(r8_1 + rdx_1);
                    rdx_1 += 1;
                    rcx_4 = (rcx_4 ^ rax_3) * 0x100000001b3;
                } while (rdx_1 < count);
            }
            
            int64_t* r13_2 = *r12 + ((rcx_4 & *(r13 + 0x30)) << 4);
            int64_t r12_1 = *r13_2;
            
            if (r12_1 != rbp)
            {
                void** rbx_1 = r13_2[1];
                void** buffer2 = &rbx_1[2];
                int64_t rax_4 = buffer2[2];
                
                if (rbx_1[5] > 0xf)
                    buffer2 = *buffer2;
                
                void* buffer1 = &rdi_1[2];
                
                if (r9_1 > 0xf)
                    buffer1 = rdi_1[2];
                
                if (count != rax_4)
                    goto label_140010376;
                
                int32_t rax_5;
                
                if (count)
                    rax_5 = memcmp(buffer1, buffer2, count);
                
                if (count && rax_5)
                {
                    r9_1 = rdi_1[5];
                label_140010376:
                    
                    if (r12_1 == rbx_1)
                    {
                    label_1400103c9:
                        int64_t** rdx_3 = rdi_1[1];
                        *rdx_3 = rsi;
                        void*** rcx_9 = rsi[1];
                        *rcx_9 = rbx_1;
                        int64_t** rax_9 = rbx_1[1];
                        *rax_9 = rdi_1;
                        rbx_1[1] = rcx_9;
                        rsi[1] = rdx_3;
                        rdi_1[1] = rax_9;
                        *r13_2 = rdi_1;
                    }
                    else
                    {
                        while (true)
                        {
                            void** rax_7 = rbx_1[1];
                            rbx_1 = rax_7;
                            void** buffer2_1 = &rax_7[2];
                            
                            if (rax_7[5] > 0xf)
                                buffer2_1 = *buffer2_1;
                            
                            void* buffer1_1;
                            
                            if (r9_1 <= 0xf)
                                buffer1_1 = &rdi_1[2];
                            else
                                buffer1_1 = rdi_1[2];
                            
                            if (count == rax_7[4])
                            {
                                int32_t rax_8;
                                
                                if (count)
                                    rax_8 = memcmp(buffer1_1, buffer2_1, count);
                                
                                if (!count || !rax_8)
                                {
                                    void* r8_5 = *rbx_1;
                                    int64_t** rdx_4 = rdi_1[1];
                                    *rdx_4 = rsi;
                                    void** rcx_10 = rsi[1];
                                    *rcx_10 = r8_5;
                                    int64_t** rax_10 = *(r8_5 + 8);
                                    *rax_10 = rdi_1;
                                    *(r8_5 + 8) = rcx_10;
                                    rsi[1] = rdx_4;
                                    rdi_1[1] = rax_10;
                                    break;
                                }
                                
                                r9_1 = rdi_1[5];
                            }
                            
                            if (r12_1 == rbx_1)
                                goto label_1400103c9;
                        }
                    }
                }
                else
                {
                    void* r8_3 = *rbx_1;
                    
                    if (r8_3 != rdi_1)
                    {
                        int64_t** rdx_2 = rdi_1[1];
                        *rdx_2 = rsi;
                        void** rcx_8 = rsi[1];
                        *rcx_8 = r8_3;
                        int64_t** rax_6 = *(r8_3 + 8);
                        *rax_6 = rdi_1;
                        *(r8_3 + 8) = rcx_8;
                        rsi[1] = rdx_2;
                        rdi_1[1] = rax_6;
                    }
                    
                    r13_2[1] = rdi_1;
                }
            }
            else
            {
                *r13_2 = rdi_1;
                r13_2[1] = rdi_1;
            }
            
            r13 = arg1;
            rdi_1 = rsi;
            result = -0x340d631b7bdddcdb;
            r12 = r13 + 0x18;
        } while (rsi != rbp);
    }
    
    return result;
}

void sub_140010470(void* arg1)
{
    FILE* rcx_1 = *(arg1 + 0x80);
    
    if (!rcx_1)
        return;
    
    /* tailcall */
    return _lock_file(rcx_1);
}

int64_t sub_140010490(float* arg1)
{
    int64_t rdx = *(arg1 + 0x10);
    int64_t rbx = *(arg1 + 0x38);
    float zmm0;
    
    if (rdx + 1 < 0)
    {
        zmm0 = (rdx + 1) >> 1 | ((rdx + 1) & 1);
        zmm0 = zmm0 + zmm0;
    }
    else
        zmm0 = rdx + 1;
    
    float zmm0_1 = ceilf(zmm0 / *arg1);
    int64_t rcx = 0;
    
    if (!(zmm0_1 < 9.22337204e+18f))
    {
        zmm0_1 = zmm0_1 - 9.22337204e+18f;
        
        if (!(zmm0_1 >= 9.22337204e+18f))
            rcx = -0x8000000000000000;
    }
    
    int64_t rax_5 = zmm0_1 + rcx;
    int64_t rcx_1 = 8;
    
    if (rax_5 > 8)
        rcx_1 = rax_5;
    
    if (rbx < rcx_1)
    {
        if (rbx >= 0x200)
            rbx = rcx_1;
        else
        {
            rbx <<= 3;
            
            if (rbx < rcx_1)
                rbx = rcx_1;
        }
    }
    
    /* tailcall */
    return sub_1400101f0(arg1, rbx);
}

char* sub_140010540(char* arg1)
{
    char* result = std::streambuf::eback();
    
    if (result != &arg1[0x70])
        return result;
    
    char* rdx_1 = *(arg1 + 0x88);
    *(arg1 + 0x90);
    /* tailcall */
    return std::streambuf::setg(arg1, rdx_1, rdx_1);
}

void stdext::threads::_Throw_lock_error() __noreturn
{
    struct std::bad_alloc::std::bad_array_new_length::VTable* exceptionObject;
    sub_140006270(&exceptionObject);
    _CxxThrowException(&exceptionObject, &data_14001eec8);
    /* no return */
}

void __scrt_throw_std_bad_alloc() __noreturn
{
    struct std::exception::std::bad_cast::VTable* exceptionObject;
    sub_1400062e0(&exceptionObject);
    _CxxThrowException(&exceptionObject, &data_14001ef58);
    /* no return */
}

void sub_1400105c0(int64_t* arg1)
{
    int64_t rdx = arg1[3];
    
    if (rdx > 0xf)
    {
        void* rax_1 = *arg1;
        void* rcx;
        
        if (rdx + 1 < 0x1000)
            rcx = rax_1;
        else
        {
            rcx = *(rax_1 - 8);
            
            if (rax_1 - rcx - 8 > 0x1f)
                trap(0xd);
        }
        
        sub_140014cdc(rcx);
    }
    
    arg1[2] = 0;
    arg1[3] = 0xf;
    *arg1 = 0;
}

int64_t sub_140010630(int64_t* arg1)
{
    int64_t rdx = arg1[3];
    
    if (rdx > 7)
    {
        void* rax_1 = *arg1;
        void* rcx;
        
        if ((rdx << 1) + 2 < 0x1000)
            rcx = rax_1;
        else
        {
            rcx = *(rax_1 - 8);
            
            if (rax_1 - rcx - 8 > 0x1f)
                trap(0xd);
        }
        
        sub_140014cdc(rcx);
    }
    
    arg1[2] = 0;
    *arg1 = 0;
    arg1[3] = 7;
    return 0;
}

int64_t sub_1400106a0(void* arg1, void** arg2, int64_t arg3)
{
    int64_t result = arg3;
    
    if (arg2 != arg3)
    {
        void** r8 = &arg2[2];
        void* r10_1 = *(arg1 + 0x18);
        int64_t r9_1 = r8[2];
        void** rbx_1 = arg2;
        void** rax_1 = *(arg1 + 8);
        void*** rax_2 = arg2[1];
        
        if (arg2[5] > 0xf)
            r8 = *r8;
        
        int64_t rcx = 0;
        int64_t rdx = -0x340d631b7bdddcdb;
        
        if (r9_1)
        {
            do
            {
                uint64_t rax_3 = *(r8 + rcx);
                rcx += 1;
                rdx = (rdx ^ rax_3) * 0x100000001b3;
            } while (rcx < r9_1);
        }
        
        int64_t rax_6 = (*(arg1 + 0x30) & rdx) << 4;
        int64_t* rcx_2 = r10_1 + 8 + rax_6;
        void*** r12_1 = rax_6 + r10_1;
        void** rax_7 = *(rax_6 + r10_1);
        int64_t rax_8 = *rcx_2;
        
        while (true)
        {
            void** rsi_1 = rbx_1;
            rbx_1 = *rbx_1;
            sub_1400105c0(&rsi_1[6]);
            sub_1400105c0(&rsi_1[2]);
            sub_140014cdc(rsi_1);
            *(arg1 + 0x10) -= 1;
            
            if (rsi_1 == rax_8)
            {
                void** rax_9;
                
                if (rax_7 != arg2)
                    rax_9 = rax_2;
                else
                {
                    rax_9 = rax_1;
                    *r12_1 = rax_9;
                }
                
                *rcx_2 = rax_9;
                
                if (rbx_1 != result)
                {
                label_1400107f5:
                    void** r8_1 = &rbx_1[2];
                    int64_t r9_2 = r8_1[2];
                    
                    if (rbx_1[5] > 0xf)
                        r8_1 = *r8_1;
                    
                    int64_t rdx_3 = 0;
                    int64_t rcx_7 = -0x340d631b7bdddcdb;
                    
                    if (r9_2)
                    {
                        do
                        {
                            uint64_t rax_10 = *(r8_1 + rdx_3);
                            rdx_3 += 1;
                            rcx_7 = (rcx_7 ^ rax_10) * 0x100000001b3;
                        } while (rdx_3 < r9_2);
                        
                        result = arg3;
                    }
                    
                    int64_t rcx_10 = (rcx_7 & *(arg1 + 0x30)) * 2;
                    int64_t r12_2 = *(r10_1 + (rcx_10 << 3) + 8);
                    void** rax_11 = r10_1 + (rcx_10 << 3);
                    
                    do
                    {
                        void** rsi_2 = rbx_1;
                        rbx_1 = *rbx_1;
                        sub_1400105c0(&rsi_2[6]);
                        sub_1400105c0(&rsi_2[2]);
                        sub_140014cdc(rsi_2);
                        *(arg1 + 0x10) -= 1;
                        
                        if (rsi_2 == r12_2)
                        {
                            *rax_11 = rax_1;
                            *(r10_1 + (rcx_10 << 3) + 8) = rax_1;
                            
                            if (rbx_1 != result)
                                goto label_1400107f5;
                            
                            goto label_1400108bd;
                        }
                    } while (rbx_1 != result);
                    
                    *rax_11 = rbx_1;
                }
                
                break;
            }
            
            if (rbx_1 == result)
            {
                if (rax_7 == arg2)
                    *r12_1 = rbx_1;
                
                break;
            }
        }
        
    label_1400108bd:
        *rax_2 = rbx_1;
        rbx_1[1] = rax_2;
    }
    
    return result;
}

void sub_140010900(void* arg1)
{
    FILE* rcx_1 = *(arg1 + 0x80);
    
    if (!rcx_1)
        return;
    
    /* tailcall */
    return _unlock_file(rcx_1);
}

void sub_140010920() __noreturn
{
    std::_Xlength_error("string too long");
    /* no return */
}

void sub_140010940() __noreturn
{
    std::_Xlength_error("vector too long");
    /* no return */
}

void sub_140010960() __noreturn
{
    std::_Xout_of_range("invalid string position");
    /* no return */
}

void sub_140010980(void* arg1)
{
    int64_t rcx = *(arg1 + 0x10);
    
    if (!rcx)
        return;
    
    int64_t* r14_1 = *(arg1 + 8);
    
    if (*(arg1 + 0x38) >> 3 > rcx)
        /* tailcall */
        return sub_1400106a0(arg1, *r14_1, r14_1);
    
    *r14_1[1] = 0;
    int64_t* i_1 = *r14_1;
    
    if (i_1)
    {
        int64_t* i;
        
        do
        {
            i = *i_1;
            sub_1400105c0(&i_1[6]);
            sub_1400105c0(&i_1[2]);
            sub_140014cdc(i_1);
            i_1 = i;
        } while (i);
    }
    
    int64_t* rax_5 = *(arg1 + 8);
    *rax_5 = rax_5;
    void* rax_6 = *(arg1 + 8);
    *(rax_6 + 8) = rax_6;
    *(arg1 + 0x10) = 0;
    int64_t rdx_4 = *(arg1 + 0x20);
    int64_t* rcx_6 = *(arg1 + 0x18);
    int64_t arg_8 = *(arg1 + 8);
    sub_140005a10(rcx_6, rdx_4, &arg_8);
}

char* sub_140010a60(char* arg1)
{
    char* result;
    
    if (!*(arg1 + 0x80))
        result = nullptr;
    else
    {
        if (std::streambuf::eback() == &arg1[0x70])
        {
            char* rdx_2 = *(arg1 + 0x88);
            std::streambuf::setg(arg1, rdx_2, rdx_2);
        }
        
        char* result_1 = nullptr;
        
        if (sub_140010100(arg1))
            result_1 = arg1;
        
        result = nullptr;
        
        if (!fclose(*(arg1 + 0x80)))
            result = result_1;
    }
    
    arg1[0x7c] = 0;
    arg1[0x71] = 0;
    std::streambuf::_Init();
    *(arg1 + 0x80) = 0;
    *(arg1 + 0x74) = data_140021940;
    *(arg1 + 0x68) = 0;
    return result;
}

void sub_140010b10()
{
    int64_t* rbx = data_1400218b0;
    int64_t rdi = data_1400218b8;
    
    if (rbx == rdi)
        return;
    
    do
    {
        CloseHandle(*rbx);
        rbx = &rbx[1];
    } while (rbx != rdi);
    
    int64_t rbx_1 = data_1400218b0;
    
    if (rbx_1 != data_1400218b8)
        data_1400218b8 = rbx_1;
}

char** sub_140010b70(char** arg1, void** arg2)
{
    uint64_t count_8;
    uint64_t count_9 = count_8;
    void** buffer1_8 = arg2;
    char** var_40 = arg1;
    uint64_t count_10 = arg2[2];
    int64_t rcx;
    
    if (count_10)
    {
        rcx = arg2[3];
        
        if (rcx > 0xf)
            arg2 = *arg2;
    }
    
    if (!count_10 || *arg2 != 0x24)
    {
        int64_t var_60_1 = 0;
        int64_t var_58_1 = 8;
        int64_t var_50_1 = 0xf;
        int64_t buffer2;
        __builtin_strncpy(&buffer2, "DFString", 9);
        int32_t rax_2;
        
        if (count_10 >= 8)
        {
            count_8 = 8;
            
            if (count_10 < 8)
                count_8 = count_10;
            
            void** buffer1 = buffer1_8;
            
            if (buffer1_8[3] > 0xf)
                buffer1 = *buffer1_8;
            
            uint64_t count = count_8;
            
            if (8 < count_8)
                count = 8;
            
            rax_2 = memcmp(buffer1, &buffer2, count);
        }
        
        if (count_10 < 8 || rax_2 || count_8 < 8 || count_8 > 8)
            count_8 = 0;
        else
            count_8 = 1;
        
        int64_t r12_1 = 5;
        
        if (!count_8)
        {
            buffer2 = {0};
            int64_t var_58_2 = 7;
            int64_t var_50_2 = 0xf;
            __builtin_strncpy(&buffer2, "FString", 8);
            uint64_t count_11 = buffer1_8[2];
            int32_t rax_5;
            
            if (count_11 >= 7)
            {
                count_8 = 7;
                
                if (count_11 < 7)
                    count_8 = count_11;
                
                void** buffer1_1 = buffer1_8;
                
                if (buffer1_8[3] > 0xf)
                    buffer1_1 = *buffer1_8;
                
                uint64_t count_1 = count_8;
                
                if (7 < count_8)
                    count_1 = 7;
                
                rax_5 = memcmp(buffer1_1, &buffer2, count_1);
            }
            
            if (count_11 < 7 || rax_5 || count_8 < 7 || count_8 > 7)
                count_8 = 0;
            else
                count_8 = 1;
            
            if (!count_8)
            {
                buffer2 = {0};
                int64_t var_58_3 = 6;
                int64_t var_50_3 = 0xf;
                __builtin_strncpy(&buffer2, "DFFlag", 7);
                uint64_t count_12 = buffer1_8[2];
                int32_t rax_8;
                
                if (count_12 >= 6)
                {
                    count_8 = 6;
                    
                    if (count_12 < 6)
                        count_8 = count_12;
                    
                    void** buffer1_2;
                    
                    if (buffer1_8[3] <= 0xf)
                        buffer1_2 = buffer1_8;
                    else
                        buffer1_2 = *buffer1_8;
                    
                    uint64_t count_2 = count_8;
                    
                    if (6 < count_8)
                        count_2 = 6;
                    
                    rax_8 = memcmp(buffer1_2, &buffer2, count_2);
                }
                
                if (count_12 < 6 || rax_8 || count_8 < 6 || count_8 > 6)
                    count_8 = 0;
                else
                    count_8 = 1;
                
                if (!count_8)
                {
                    buffer2 = {0};
                    int64_t var_58_4 = 5;
                    int64_t var_50_4 = 0xf;
                    __builtin_strncpy(&buffer2, "FFlag", 6);
                    uint64_t count_13 = buffer1_8[2];
                    int32_t rax_9;
                    
                    if (count_13 >= 5)
                    {
                        count_8 = 5;
                        
                        if (count_13 < 5)
                            count_8 = count_13;
                        
                        void** buffer1_3;
                        
                        if (buffer1_8[3] <= 0xf)
                            buffer1_3 = buffer1_8;
                        else
                            buffer1_3 = *buffer1_8;
                        
                        uint64_t count_3 = count_8;
                        
                        if (5 < count_8)
                            count_3 = 5;
                        
                        rax_9 = memcmp(buffer1_3, &buffer2, count_3);
                    }
                    
                    if (count_13 < 5 || rax_9 || count_8 < 5 || count_8 > 5)
                        count_8 = 0;
                    else
                        count_8 = 1;
                    
                    if (count_8)
                        goto label_140011095;
                    
                    buffer2 = {0};
                    int64_t var_58_5 = 5;
                    int64_t var_50_5 = 0xf;
                    __builtin_strncpy(&buffer2, "DFInt", 5);
                    *(&buffer2 + 5) = count_8;
                    uint64_t count_14 = buffer1_8[2];
                    int32_t rax_10;
                    
                    if (count_14 >= 5)
                    {
                        count_8 = 5;
                        
                        if (count_14 < 5)
                            count_8 = count_14;
                        
                        void** buffer1_4;
                        
                        if (buffer1_8[3] <= 0xf)
                            buffer1_4 = buffer1_8;
                        else
                            buffer1_4 = *buffer1_8;
                        
                        uint64_t count_4 = count_8;
                        
                        if (5 < count_8)
                            count_4 = 5;
                        
                        rax_10 = memcmp(buffer1_4, &buffer2, count_4);
                    }
                    
                    if (count_14 < 5 || rax_10 || count_8 < 5 || count_8 > 5)
                        count_8 = 0;
                    else
                        count_8 = 1;
                    
                    if (count_8)
                        goto label_140011095;
                    
                    buffer2 = {0};
                    r12_1 = 4;
                    int64_t var_58_6 = 4;
                    int64_t var_50_6 = 0xf;
                    __builtin_strncpy(&buffer2, "FInt", 4);
                    *(&buffer2 + 4) = count_8;
                    uint64_t count_15 = buffer1_8[2];
                    int32_t rax_11;
                    
                    if (count_15 >= 4)
                    {
                        count_8 = 4;
                        
                        if (count_15 < 4)
                            count_8 = count_15;
                        
                        void** buffer1_5;
                        
                        if (buffer1_8[3] <= 0xf)
                            buffer1_5 = buffer1_8;
                        else
                            buffer1_5 = *buffer1_8;
                        
                        uint64_t count_5 = count_8;
                        
                        if (4 < count_8)
                            count_5 = 4;
                        
                        rax_11 = memcmp(buffer1_5, &buffer2, count_5);
                    }
                    
                    if (count_15 < 4 || rax_11 || count_8 < 4 || count_8 > 4)
                        count_8 = 0;
                    else
                        count_8 = 1;
                    
                    if (count_8)
                        goto label_140011095;
                    
                    buffer2 = {0};
                    int64_t var_58_7 = 5;
                    int64_t var_50_7 = 0xf;
                    __builtin_strncpy(&buffer2, "DFLog", 5);
                    *(&buffer2 + 5) = count_8;
                    uint64_t count_16 = buffer1_8[2];
                    int32_t rax_12;
                    
                    if (count_16 >= 5)
                    {
                        count_8 = 5;
                        
                        if (count_16 < 5)
                            count_8 = count_16;
                        
                        void** buffer1_6;
                        
                        if (buffer1_8[3] <= 0xf)
                            buffer1_6 = buffer1_8;
                        else
                            buffer1_6 = *buffer1_8;
                        
                        uint64_t count_6 = count_8;
                        
                        if (5 < count_8)
                            count_6 = 5;
                        
                        rax_12 = memcmp(buffer1_6, &buffer2, count_6);
                    }
                    
                    if (count_16 < 5 || rax_12 || count_8 < 5 || count_8 > 5)
                        count_8 = 0;
                    else
                        count_8 = 1;
                    
                    if (count_8)
                    {
                        r12_1 = 5;
                    label_140011095:
                        sub_140012dd0(buffer1_8, arg1, r12_1, -ffffffffffffffff);
                    }
                    else
                    {
                        buffer2 = {0};
                        int64_t var_58_8 = 4;
                        int64_t var_50_8 = 0xf;
                        __builtin_strncpy(&buffer2, "FLog", 4);
                        *(&buffer2 + 4) = count_8;
                        uint64_t count_17 = buffer1_8[2];
                        int32_t rax_13;
                        
                        if (count_17 >= 4)
                        {
                            count_8 = 4;
                            
                            if (count_17 < 4)
                                count_8 = count_17;
                            
                            void** buffer1_7;
                            
                            if (buffer1_8[3] <= 0xf)
                                buffer1_7 = buffer1_8;
                            else
                                buffer1_7 = *buffer1_8;
                            
                            uint64_t count_7 = count_8;
                            
                            if (4 < count_8)
                                count_7 = 4;
                            
                            rax_13 = memcmp(buffer1_7, &buffer2, count_7);
                        }
                        
                        if (count_17 < 4 || rax_13 || count_8 < 4 || count_8 > 4)
                            count_8 = 0;
                        else
                            count_8 = 1;
                        
                        if (count_8)
                            goto label_140011095;
                        
                        sub_1400060e0(arg1, buffer1_8);
                    }
                }
                else
                    sub_140012dd0(buffer1_8, arg1, 6, -ffffffffffffffff);
            }
            else
            {
                __builtin_memset(arg1, 0, 0x20);
                void* rax_6 = buffer1_8[2];
                
                if (rax_6 < 7)
                {
                    sub_140010960();
                    /* no return */
                }
                
                char* r9_4 = -ffffffffffffffff;
                
                if (rax_6 - 7 < -1)
                    r9_4 = rax_6 - 7;
                
                if (buffer1_8[3] > 0xf)
                    buffer1_8 = *buffer1_8;
                
                sub_140004b90(arg1, buffer1_8 + 7, r9_4);
            }
        }
        else
        {
            __builtin_memset(arg1, 0, 0x20);
            void* rax_3 = buffer1_8[2];
            
            if (rax_3 < 8)
            {
                sub_140010960();
                /* no return */
            }
            
            char* r9_3 = -ffffffffffffffff;
            
            if (rax_3 - 8 < -1)
                r9_3 = rax_3 - 8;
            
            if (buffer1_8[3] > 0xf)
                buffer1_8 = *buffer1_8;
            
            sub_140004b90(arg1, &buffer1_8[1], r9_3);
        }
    }
    else if (count_10 <= 2)
    {
    label_140010bf6:
        __builtin_memset(arg1, 0, 0x20);
        int64_t rax = buffer1_8[2];
        
        if (rax < 1)
        {
            sub_140010960();
            /* no return */
        }
        
        char* r9_2 = -ffffffffffffffff;
        
        if (rax - 1 < -1)
            r9_2 = rax - 1;
        
        if (buffer1_8[3] > 0xf)
            buffer1_8 = *buffer1_8;
        
        sub_140004b90(arg1, buffer1_8 + 1, r9_2);
    }
    else
    {
        void** buffer1_10 = buffer1_8;
        
        if (rcx > 0xf)
            buffer1_10 = *buffer1_8;
        
        if (*(buffer1_10 + 1) != 0x7b)
            goto label_140010bf6;
        
        void** buffer1_9;
        
        if (rcx <= 0xf)
            buffer1_9 = buffer1_8;
        else
            buffer1_9 = *buffer1_8;
        
        if (*(buffer1_9 + count_10 - 1) != 0x7d)
            goto label_140010bf6;
        
        sub_140012dd0(buffer1_8, arg1, 2, count_10 - 3);
    }
    
    return arg1;
}

void* sub_1400110d0(HANDLE arg1)
{
    uint32_t lpcbNeeded;
    HMODULE lphModule;
    
    if (K32EnumProcessModules(arg1, &lphModule, 8, &lpcbNeeded))
    {
        int64_t rdx_1 = data_1400214d8;
        
        if (rdx_1)
            return lphModule + rdx_1;
        
        void* __offset(HINSTANCE__, 0x500000) lpAddress = &lphModule[0x140000];
        MEMORY_BASIC_INFORMATION buffer;
        
        if (VirtualQueryEx(arg1, lpAddress, &buffer, 0x30))
        {
            uint64_t i;
            
            do
            {
                if (!(buffer.Protect & 0xf0))
                    lpAddress = buffer.BaseAddress + buffer.RegionSize;
                else
                {
                    int64_t* lpBuffer = malloc(buffer.RegionSize);
                    
                    if (lpBuffer)
                    {
                        uint64_t RegionSize = buffer.RegionSize;
                        uint64_t numberOfBytesRead;
                        
                        if (!ReadProcessMemory(arg1, buffer.BaseAddress, lpBuffer, RegionSize, 
                                &numberOfBytesRead) || numberOfBytesRead != RegionSize)
                            free(lpBuffer);
                        else
                        {
                            int64_t* lpBuffer_1 = lpBuffer;
                            void* r8_5 = buffer.RegionSize - 0x30 + lpBuffer;
                            
                            if (lpBuffer < r8_5)
                            {
                                do
                                {
                                    if ((*lpBuffer_1 & 0xffffffffffffff) == 0xd8b4838ec8348
                                        && (*(lpBuffer_1 + 0xb) & 0xffffff) == 0x58d4c
                                        && *(lpBuffer_1 + 0x12) == 0xb941)
                                    {
                                        int64_t rbx_4 = *(lpBuffer_1 + 7) - lpBuffer + lpBuffer_1
                                            + buffer.BaseAddress;
                                        data_1400214d8 = rbx_4 + 0xb - lphModule;
                                        free(lpBuffer);
                                        return rbx_4 + 0xb;
                                    }
                                    
                                    lpBuffer_1 += 1;
                                } while (lpBuffer_1 < r8_5);
                            }
                            
                            free(lpBuffer);
                            lpAddress = buffer.BaseAddress + buffer.RegionSize;
                        }
                    }
                }
                
                i = VirtualQueryEx(arg1, lpAddress, &buffer, 0x30);
            } while (i);
        }
    }
    
    return 0;
}

int64_t sub_1400112a0(void* arg1, class std::locale* arg2)
{
    class std::locale::facet* rax = sub_140005cd0(arg2);
    char result = std::codecvt_base::always_noconv();
    
    if (!result)
    {
        *(arg1 + 0x68) = rax;
        /* tailcall */
        return std::streambuf::_Init();
    }
    
    *(arg1 + 0x68) = 0;
    return result;
}

struct FVarDescriptor::FVarDescriptorBool::VTable** sub_1400112f0(HANDLE arg1, int64_t arg2, int64_t* arg3, int32_t* arg4)
{
    __chkstk(0x1518);
    void var_1558;
    int64_t rax_1 = __security_cookie ^ &var_1558;
    HMODULE var_1510;
    uint32_t lpcbNeeded;
    struct FVarDescriptor::FVarDescriptorBool::VTable** result;
    uint64_t var_1528;
    int64_t buffer_2;
    
    if (K32EnumProcessModules(arg1, &var_1510, 8, &lpcbNeeded))
    {
        if (!ReadProcessMemory(arg1, arg2, &buffer_2, 8, &var_1528) || var_1528 != 8)
        {
            *arg4 = 3;
            result = nullptr;
        }
        else
        {
            int64_t rsi_1 = -0x340d631b7bdddcdb;
            uint64_t rbx_1 = arg3[2];
            
            if (rbx_1)
            {
                int64_t rcx_1 = 0;
                
                do
                {
                    int64_t* rax_4;
                    
                    if (arg3[3] <= 0xf)
                        rax_4 = arg3;
                    else
                        rax_4 = *arg3;
                    
                    rsi_1 = (rsi_1 ^ *(rax_4 + rcx_1)) * 0x100000001b3;
                    rcx_1 += 1;
                } while (rcx_1 < rbx_1);
            }
            
            int64_t buffer_5;
            
            if (!ReadProcessMemory(arg1, buffer_2 + 0x30, &buffer_5, 8, &var_1528) || var_1528 != 8)
            {
            label_140011599:
                *arg4 = 6;
                result = nullptr;
            }
            else
            {
                int64_t r12_2 = buffer_5 & rsi_1;
                int64_t buffer_4;
                
                if (!ReadProcessMemory(arg1, buffer_2 + 0x18, &buffer_4, 8, &var_1528))
                    goto label_140011599;
                
                int64_t r12_3 = r12_2 << 4;
                
                if (var_1528 != 8)
                    goto label_140011599;
                
                int64_t buffer_1;
                
                if (!ReadProcessMemory(arg1, buffer_4 + 8 + r12_3, &buffer_1, 8, &var_1528)
                        || var_1528 != 8)
                    goto label_140011599;
                
                int64_t buffer_3;
                
                if (!ReadProcessMemory(arg1, buffer_2 + 8, &buffer_3, 8, &var_1528)
                        || var_1528 != 8)
                    goto label_140011599;
                
                int32_t r13_1 = 4;
                
                if (buffer_1 == buffer_3)
                {
                label_140011c12:
                    *arg4 = 4;
                    result = nullptr;
                }
                else
                {
                    if (!ReadProcessMemory(arg1, buffer_4 + r12_3, &buffer_3, 8, &var_1528)
                            || var_1528 != 8)
                        goto label_140011599;
                    
                    int64_t rax_12 = malloc(rbx_1);
                    
                    if (!rax_12)
                        goto label_140011599;
                    
                    int64_t lpBaseAddress_2 = buffer_1;
                    uint64_t var_14f8;
                    
                    while (true)
                    {
                        void buffer_8;
                        int64_t var_1478;
                        
                        if (ReadProcessMemory(arg1, lpBaseAddress_2, &buffer_8, 0x38, &var_1528)
                            && var_1528 == 0x38)
                        {
                            if (var_1478 != rbx_1)
                            {
                            label_1400115d7:
                                
                                if (buffer_1 == buffer_3)
                                {
                                    free(rax_12);
                                    goto label_140011c12;
                                }
                                
                                int64_t lpBaseAddress_3;
                                lpBaseAddress_2 = lpBaseAddress_3;
                                buffer_1 = lpBaseAddress_2;
                                continue;
                            }
                            else
                            {
                                int64_t lpBaseAddress;
                                
                                if (rbx_1 < 0x10)
                                {
                                    memcpy(rax_12, &lpBaseAddress, rbx_1);
                                label_1400115b9:
                                    int64_t* buffer1;
                                    
                                    if (arg3[3] <= 0xf)
                                        buffer1 = arg3;
                                    else
                                        buffer1 = *arg3;
                                    
                                    if (!memcmp(buffer1, rax_12, rbx_1))
                                        break;
                                    
                                    goto label_1400115d7;
                                }
                                
                                if (ReadProcessMemory(arg1, lpBaseAddress, rax_12, rbx_1, &var_14f8)
                                        && var_14f8 == rbx_1)
                                    goto label_1400115b9;
                            }
                        }
                        free(rax_12);
                        goto label_140011599;
                    }
                    
                    free(rax_12);
                    int64_t lpBaseAddress_1;
                    
                    if (!lpBaseAddress_1)
                        goto label_140011c12;
                    
                    uint64_t numberOfBytesRead;
                    int64_t buffer_6;
                    
                    if (!ReadProcessMemory(arg1, lpBaseAddress_1, &buffer_6, 8, &numberOfBytesRead)
                            || numberOfBytesRead != 8)
                        goto label_140011599;
                    
                    int64_t buffer_10 = buffer_6;
                    
                    if (!buffer_10)
                        goto label_140011c12;
                    
                    int64_t buffer_7;
                    
                    if (!ReadProcessMemory(arg1, buffer_10 - 8, &buffer_7, 8, &numberOfBytesRead)
                            || numberOfBytesRead != 8)
                        goto label_140011599;
                    
                    int64_t buffer_11 = buffer_7;
                    
                    if (!buffer_11)
                        goto label_140011c12;
                    
                    if (!ReadProcessMemory(arg1, buffer_11 + 0xc, &var_14f8, 4, &numberOfBytesRead)
                            || numberOfBytesRead != 4)
                        goto label_140011599;
                    
                    uint64_t rax_20 = var_14f8;
                    
                    if (!rax_20)
                        goto label_140011c12;
                    
                    char var_1458[0x400];
                    
                    if (!ReadProcessMemory(arg1, var_1510 + rax_20 + 0x10, &var_1458, 0x400, 
                            &numberOfBytesRead) || numberOfBytesRead != 0x400)
                        goto label_140011599;
                    
                    int128_t var_14b8;
                    __builtin_memset(&var_14b8, 0, 0x20);
                    sub_140004b90(&var_14b8, &var_1458, strlen(&var_1458));
                    int128_t* rdi_1 = &var_14b8;
                    int64_t var_14a0;
                    
                    if (var_14a0 > 0xf)
                        rdi_1 = var_14b8;
                    
                    void* var_14a8;
                    
                    if (var_14a8 >= 0xc)
                    {
                        uint8_t (* rbx_2)[0x20] = var_14a8 + rdi_1;
                        uint8_t (* rax_25)[0x20] =
                            j_sub_140014970(rdi_1, rbx_2, "Unregistered", 0xc);
                        
                        if (rax_25 == rbx_2 || rax_25 - rdi_1 == -1)
                            goto label_140011779;
                        
                        goto label_140011bbf;
                    }
                    
                label_140011779:
                    int32_t rbx_3 = data_1400214bc;
                    int64_t rax_35;
                    struct FVarDescriptor::FVarDescriptorBool::VTable** result_1;
                    uint64_t var_1508;
                    
                    if (rbx_3)
                    {
                    label_140011851:
                        char buffer;
                        
                        if (ReadProcessMemory(arg1, rbx_3 - 0x10 + lpBaseAddress_1, &buffer, 1, 
                            &var_1508) && var_1508 == 1)
                        {
                            char buffer_12 = buffer;
                            
                            if (buffer_12 & 2 && !sub_140005c90(arg1, 
                                data_1400214bc - 0x10 + lpBaseAddress_1, buffer_12 & 0xfd))
                            {
                                r13_1 = 7;
                                goto label_140011bbf;
                            }
                        }
                        
                        if (!ReadProcessMemory(arg1, data_1400214bc + lpBaseAddress_1, &var_1528, 
                                8, &var_1508) || var_1508 != 8)
                            goto label_140011bb9;
                        
                        void* rcx_25 = var_14a8;
                        int128_t* rdi_3 = &var_14b8;
                        rax_35 = var_14a0;
                        
                        if (rax_35 > 0xf)
                            rdi_3 = var_14b8;
                        
                        if (rcx_25 < 5)
                            goto label_140011961;
                        
                        uint8_t (* rbx_4)[0x20] = rcx_25 + rdi_3;
                        uint8_t (* rax_36)[0x20] = j_sub_140014970(rdi_3, rbx_4, "FFlag", 5);
                        
                        if (rax_36 == rbx_4 || rax_36 - rdi_3 == -1)
                        {
                            rax_35 = var_14a0;
                            rcx_25 = var_14a8;
                        label_140011961:
                            int128_t* rdi_4 = &var_14b8;
                            
                            if (rax_35 > 0xf)
                                rdi_4 = var_14b8;
                            
                            if (rcx_25 < 3)
                                goto label_1400119a6;
                            
                            uint8_t (* rbx_5)[0x20] = rdi_4 + rcx_25;
                            uint8_t (* rax_40)[0x20] = j_sub_140014970(rdi_4, rbx_5, "int", 3);
                            
                            if (rax_40 == rbx_5 || rax_40 - rdi_4 == -1)
                            {
                                rax_35 = var_14a0;
                                rcx_25 = var_14a8;
                            label_1400119a6:
                                int128_t* rdi_5 = &var_14b8;
                                
                                if (rax_35 > 0xf)
                                    rdi_5 = var_14b8;
                                
                                if (rcx_25 < 3)
                                    goto label_140011a26;
                                
                                uint8_t (* rbx_6)[0x20] = rcx_25 + rdi_5;
                                uint8_t (* rax_42)[0x20] = j_sub_140014970(rdi_5, rbx_6, "@H@", 3);
                                
                                if (rax_42 != rbx_6 && rax_42 - rdi_5 != -1)
                                    goto label_1400119e8;
                                
                                rax_35 = var_14a0;
                                rcx_25 = var_14a8;
                            label_140011a26:
                                int128_t* rdi_6 = &var_14b8;
                                
                                if (rax_35 > 0xf)
                                    rdi_6 = var_14b8;
                                
                                if (rcx_25 < 6)
                                    goto label_140011a6f;
                                
                                uint8_t (* rbx_7)[0x20] = rcx_25 + rdi_6;
                                uint8_t (* rax_46)[0x20] =
                                    j_sub_140014970(rdi_6, rbx_7, "string", 6);
                                
                                if (rax_46 == rbx_7 || rax_46 - rdi_6 == -1)
                                {
                                    rax_35 = var_14a0;
                                    rcx_25 = var_14a8;
                                label_140011a6f:
                                    uint8_t (* rdi_7)[0x20] = &var_14b8;
                                    
                                    if (rax_35 > 0xf)
                                        rdi_7 = var_14b8;
                                    
                                    if (rcx_25 < 6)
                                        goto label_140011ab4;
                                    
                                    uint8_t (* rbx_8)[0x20] = rcx_25 + rdi_7;
                                    uint8_t (* rax_48)[0x20] =
                                        j_sub_140014970(rdi_7, rbx_8, "String", 6);
                                    
                                    if (rax_48 != rbx_8 && rax_48 - rdi_7 != -1)
                                        goto label_140011af6;
                                    
                                    rax_35 = var_14a0;
                                    rcx_25 = var_14a8;
                                label_140011ab4:
                                    uint8_t (* rdi_8)[0x20] = &var_14b8;
                                    
                                    if (rax_35 > 0xf)
                                        rdi_8 = var_14b8;
                                    
                                    if (rcx_25 < 0xc)
                                        goto label_140011b34;
                                    
                                    uint8_t (* rbx_9)[0x20] = rcx_25 + rdi_8;
                                    uint8_t (* rax_50)[0x20] =
                                        j_sub_140014970(rdi_8, rbx_9, "basic_string", 0xc);
                                    
                                    if (rax_50 != rbx_9 && rax_50 - rdi_8 != -1)
                                        goto label_140011af6;
                                    
                                    rax_35 = var_14a0;
                                    rcx_25 = var_14a8;
                                label_140011b34:
                                    uint8_t (* rdi_9)[0x20] = &var_14b8;
                                    
                                    if (rax_35 > 0xf)
                                        rdi_9 = var_14b8;
                                    
                                    if (rcx_25 < 7)
                                    {
                                        *arg4 = 5;
                                        result_1 = nullptr;
                                    }
                                    else
                                    {
                                        uint8_t (* rbx_10)[0x20] = rcx_25 + rdi_9;
                                        uint8_t (* rax_54)[0x20] =
                                            j_sub_140014970(rdi_9, rbx_10, "Channel", 7);
                                        
                                        if (rax_54 == rbx_10 || rax_54 - rdi_9 == -1)
                                        {
                                            rax_35 = var_14a0;
                                            *arg4 = 5;
                                            result_1 = nullptr;
                                        }
                                        else
                                        {
                                            struct FVarDescriptor::FVarDescriptorBool::VTable** 
                                                result_5 = operator new(0x10);
                                            result_1 = result_5;
                                            
                                            if (!result_5)
                                                result_1 = nullptr;
                                            else
                                                *result_1 = &FVarDescriptorLog::`vftable'{for `FVarDescriptor'};
                                            
                                            result_1[1] = 3;
                                            *(result_1 + 0xc) = var_1528 - var_1510;
                                            *arg4 = 0;
                                            rax_35 = var_14a0;
                                        }
                                    }
                                }
                                else
                                {
                                label_140011af6:
                                    struct FVarDescriptor::FVarDescriptorBool::VTable** result_4 =
                                        operator new(0x10);
                                    result_1 = result_4;
                                    
                                    if (!result_4)
                                        result_1 = nullptr;
                                    else
                                        *result_1 =
                                            &FVarDescriptorString::`vftable'{for `FVarDescriptor'};
                                    
                                    result_1[1] = 2;
                                    *(result_1 + 0xc) = var_1528 - var_1510;
                                    *arg4 = 0;
                                    rax_35 = var_14a0;
                                }
                            }
                            else
                            {
                            label_1400119e8:
                                struct FVarDescriptor::FVarDescriptorBool::VTable** result_3 =
                                    operator new(0x10);
                                result_1 = result_3;
                                
                                if (!result_3)
                                    result_1 = nullptr;
                                else
                                    *result_1 = &FVarDescriptorInt::`vftable'{for `FVarDescriptor'};
                                
                                result_1[1] = 1;
                                *(result_1 + 0xc) = var_1528 - var_1510;
                                *arg4 = 0;
                                rax_35 = var_14a0;
                            }
                        }
                        else
                        {
                            struct FVarDescriptor::FVarDescriptorBool::VTable** result_2 =
                                operator new(0x10);
                            result_1 = result_2;
                            
                            if (!result_2)
                                result_1 = nullptr;
                            else
                                *result_1 = &FVarDescriptorBool::`vftable'{for `FVarDescriptor'};
                            
                            result_1[1] = 0;
                            *(result_1 + 0xc) = var_1528 - var_1510;
                            *arg4 = 0;
                            rax_35 = var_14a0;
                        }
                    }
                    else
                    {
                        void buffer_9;
                        
                        if (ReadProcessMemory(arg1, var_1510, &buffer_9, 0x1000, &numberOfBytesRead)
                            && numberOfBytesRead == 0x1000)
                        {
                            int32_t var_101c;
                            void var_1008;
                            uint64_t rdi_2 = *(&var_1008 + var_101c);
                            rbx_3 = 8;
                            
                            while (true)
                            {
                                if (ReadProcessMemory(arg1, rbx_3 + lpBaseAddress_1, &var_1508, 8, 
                                    &numberOfBytesRead) && numberOfBytesRead == 8
                                    && var_1508 - var_1510 < rdi_2)
                                {
                                    data_1400214bc = rbx_3;
                                    break;
                                }
                                
                                rbx_3 += 8;
                                
                                if (rbx_3 >= 0x100)
                                {
                                    rbx_3 = data_1400214bc;
                                    break;
                                }
                            }
                            
                            goto label_140011851;
                        }
                        
                    label_140011bb9:
                        r13_1 = 6;
                    label_140011bbf:
                        *arg4 = r13_1;
                        result_1 = nullptr;
                        rax_35 = var_14a0;
                    }
                    
                    if (rax_35 > 0xf)
                    {
                        void* rcx_33 = var_14b8;
                        
                        if (rax_35 + 1 >= 0x1000)
                        {
                            void* rax_58 = *(rcx_33 - 8);
                            
                            if (rcx_33 - rax_58 - 8 > 0x1f)
                                trap(0xd);
                            
                            rcx_33 = rax_58;
                        }
                        
                        sub_140014cdc(rcx_33);
                    }
                    
                    result = result_1;
                }
            }
        }
    }
    else
    {
        *arg4 = 2;
        result = nullptr;
    }
    __security_check_cookie(rax_1 ^ &var_1558);
    return result;
}

uint64_t sub_140011c50(char* arg1, int32_t arg2)
{
    void var_88;
    int64_t _Last2 = __security_cookie ^ &var_88;
    uint64_t result;
    
    if (arg2 != 0xffffffff)
    {
        char* rax_2 = std::streambuf::pptr();
        char* rax_3;
        char* rax_4;
        
        if (rax_2)
        {
            rax_3 = std::streambuf::epptr();
            rax_4 = std::streambuf::pptr();
        }
        
        if (rax_2 && rax_4 < rax_3)
        {
            *std::streambuf::_Pninc() = arg2;
            result = arg2;
        }
        else if (!*(arg1 + 0x80))
            result = 0xffffffff;
        else
        {
            if (std::streambuf::eback() == &arg1[0x70])
            {
                char* rdx = *(arg1 + 0x88);
                std::streambuf::setg(arg1, rdx, rdx);
            }
            
            class std::codecvt<unsigned short, char, _Mbstatet>* rcx_2 = *(arg1 + 0x68);
            
            if (rcx_2)
            {
                char _First1 = arg2;
                uint16_t _Last1;
                char* _Mid2;
                uint16_t const* _Mid1;
                char var_30[0x20];
                int32_t rax_8 = std::codecvt<char, char, struct _Mbstatet>::out(rcx_2, &arg1[0x74], 
                    &_First1, &_Last1, &_Mid1, &var_30, &_Last2, &_Mid2);
                
                if (!rax_8 || rax_8 == 1)
                {
                    char* _Mid2_1 = _Mid2;
                    uint64_t _ElementCount = _Mid2_1 - &var_30;
                    
                    if (_Mid2_1 == &var_30)
                    {
                    label_140011dc4:
                        arg1[0x71] = 1;
                        int32_t result_3 = -1;
                        
                        if (_Mid1 != &_First1)
                            result_3 = arg2;
                        
                        result = result_3;
                    }
                    else
                    {
                        if (_ElementCount == fwrite(&var_30, 1, _ElementCount, *(arg1 + 0x80)))
                            goto label_140011dc4;
                        
                        result = 0xffffffff;
                    }
                }
                else if (rax_8 != 3)
                    result = 0xffffffff;
                else
                {
                    int32_t result_2 = -1;
                    
                    if (fputc(_First1, *(arg1 + 0x80)) != 0xffffffff)
                        result_2 = arg2;
                    
                    result = result_2;
                }
            }
            else
            {
                int32_t result_1 = -1;
                
                if (fputc(arg2, *(arg1 + 0x80)) != 0xffffffff)
                    result_1 = arg2;
                
                result = result_1;
            }
        }
    }
    else
        result = 0;
    
    __security_check_cookie(_Last2 ^ &var_88);
    return result;
}

uint64_t sub_140011e10(class std::basic_streambuf<unsigned short>* arg1, int32_t arg2)
{
    int32_t rsi = arg2;
    class std::streambuf* rdi = arg1;
    
    if (!std::streambuf::gptr(arg1))
    {
    label_140011e82:
        FILE* _Stream = *(rdi + 0x80);
        
        if (!_Stream || rsi == 0xffffffff)
            return 0xffffffff;
        
        int32_t rax_5;
        
        if (!*(rdi + 0x68))
            rax_5 = ungetc(rsi, _Stream);
        
        if (*(rdi + 0x68) || rax_5 == 0xffffffff)
        {
            if (std::streambuf::gptr(rdi) == rdi + 0x70)
                return 0xffffffff;
            
            *(rdi + 0x70) = rsi;
            
            if (std::streambuf::eback() != rdi + 0x70)
            {
                *(rdi + 0x88) = std::streambuf::eback();
                *(rdi + 0x90) = std::streambuf::egptr();
            }
            
            std::streambuf::setg(rdi, rdi + 0x70, rdi + 0x70);
        }
    }
    else
    {
        if (std::streambuf::eback() >= std::streambuf::gptr(rdi))
            goto label_140011e82;
        
        uint32_t rcx_2;
        
        if (rsi != 0xffffffff)
            rcx_2 = *(std::streambuf::gptr(rdi) - 1);
        
        if (rsi != 0xffffffff && rcx_2 != rsi)
            goto label_140011e82;
        
        std::streambuf::_Gndec(rdi);
        
        if (rsi == 0xffffffff)
            rsi = 0;
    }
    
    return rsi;
}

HANDLE sub_140011f30()
{
    void var_278;
    int64_t rax_1 = __security_cookie ^ &var_278;
    HANDLE result = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
    
    if (result != -1)
    {
        var_244;
        memset(&var_244, 0, 0x12c);
        struct PROCESSENTRY32 lppe;
        lppe.dwSize = 0x130;
        int32_t rsi_1 = 0;
        int32_t rbx_1 = 0;
        
        if (Process32First(result, &lppe))
        {
            BOOL i;
            
            do
            {
                var_21c;
                
                if (!strcmp(&var_21c, "Roblox.app"))
                {
                    rsi_1 += 1;
                    HANDLE rax_4 = OpenProcess(PROCESS_ALL_ACCESS, 0, lppe.th32ProcessID);
                    HANDLE var_258 = rax_4;
                    
                    if (rax_4)
                    {
                    label_140011fff:
                        HANDLE* rdx_2 = data_1400218b8;
                        
                        if (rdx_2 == data_1400218c0)
                            sub_140004c90(&data_1400218b0, rdx_2, &var_258);
                        else
                        {
                            *rdx_2 = rax_4;
                            data_1400218b8 += 8;
                        }
                        
                        rbx_1 += 1;
                    }
                    else
                    {
                        rax_4 = OpenProcess(0x438, 0, lppe.th32ProcessID);
                        var_258 = rax_4;
                        
                        if (rax_4)
                            goto label_140011fff;
                    }
                }
                
                i = Process32Next(result, &lppe);
            } while (i);
        }
        
        result = CloseHandle(result);
        
        if (rsi_1 > 0)
        {
            var_118;
            sscanf_s(&var_118, "Found %d Roblox process(es), opened %d successfully", rsi_1);
            result = sub_14000c610(&var_118, 0);
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_278);
    return result;
}

void sub_1400120b0(int64_t* arg1, int64_t arg2)
{
    int64_t r15 = arg1[2];
    
    if (r15 > arg2)
        return;
    
    int64_t rbp_1 = arg1[3];
    
    if (rbp_1 == arg2)
        return;
    
    if (rbp_1 < arg2)
    {
        int64_t rdi_1 = 0x7fffffffffffffff;
        
        if (0x7fffffffffffffff - r15 < arg2 - r15)
        {
            sub_140010920();
            /* no return */
        }
        
        int64_t rcx_3 = arg2 | 0xf;
        uint64_t rdx_1;
        
        if (rcx_3 <= 0x7fffffffffffffff)
            rdx_1 = rbp_1 >> 1;
        
        void* r14_1;
        uint64_t rcx_4;
        
        if (rcx_3 > 0x7fffffffffffffff || rbp_1 > 0x7fffffffffffffff - rdx_1)
        {
            rcx_4 = -0x7fffffffffffffd9;
        label_14001216c:
            int64_t rax_5 = operator new(rcx_4);
            
            if (!rax_5)
                trap(0xd);
            
            r14_1 = (rax_5 + 0x27) & 0xffffffffffffffe0;
            *(r14_1 - 8) = rax_5;
        }
        else
        {
            int64_t rax_3 = rdx_1 + rbp_1;
            rdi_1 = rcx_3;
            
            if (rcx_3 < rax_3)
                rdi_1 = rax_3;
            
            if (rdi_1 != -1)
            {
                if (rdi_1 + 1 >= 0x1000)
                {
                    rcx_4 = rdi_1 + 0x28;
                    
                    if (rcx_4 > rdi_1 + 1)
                        goto label_14001216c;
                    
                    stdext::threads::_Throw_lock_error();
                    /* no return */
                }
                
                r14_1 = operator new(rdi_1 + 1);
            }
            else
                r14_1 = nullptr;
        }
        arg1[2] = arg2;
        arg1[3] = rdi_1;
        
        if (rbp_1 <= 0xf)
        {
            memcpy(r14_1, arg1, r15 + 1);
            *arg1 = r14_1;
            arg1[2] = r15;
        }
        else
        {
            void* rdi_2 = *arg1;
            memcpy(r14_1, rdi_2, r15 + 1);
            
            if (rbp_1 + 1 < 0x1000)
            {
                sub_140014cdc(rdi_2);
                *arg1 = r14_1;
                arg1[2] = r15;
            }
            else
            {
                int64_t rcx_7 = *(rdi_2 - 8);
                
                if (rdi_2 - rcx_7 - 8 > 0x1f)
                    trap(0xd);
                
                sub_140014cdc(rcx_7);
                *arg1 = r14_1;
                arg1[2] = r15;
            }
        }
    }
    else if (arg2 <= 0xf && rbp_1 > 0xf)
    {
        void* rdi_5 = *arg1;
        memcpy(arg1, rdi_5, r15 + 1);
        
        if (arg1[3] + 1 < 0x1000)
        {
            sub_140014cdc(rdi_5);
            arg1[3] = 0xf;
        }
        else
        {
            void* rcx_9 = *(rdi_5 - 8);
            
            if (rdi_5 - rcx_9 - 8 > 0x1f)
                trap(0xd);
            
            sub_140014cdc(rcx_9);
            arg1[3] = 0xf;
        }
    }
}

int64_t* sub_140012290(class std::basic_streambuf<unsigned short>* arg1, int64_t* arg2, int64_t arg3, int32_t arg4)
{
    int64_t _Offset = arg3;
    int64_t* rdi = arg1;
    
    if (std::streambuf::gptr(arg1) == &rdi[0xe] && arg4 == 1 && !rdi[0xd])
        _Offset -= 1;
    
    if (rdi[0x10] && sub_140010100(rdi))
    {
        int32_t rax_2;
        
        if (_Offset || arg4 != 1)
            rax_2 = _fseeki64(rdi[0x10], _Offset, arg4);
        
        int64_t _Position;
        
        if (((!_Offset && arg4 == 1) || !rax_2) && !fgetpos(rdi[0x10], &_Position))
        {
            sub_140010540(rdi);
            int64_t rcx_4 = *(rdi + 0x74);
            *arg2 = _Position;
            arg2[1] = 0;
            arg2[2] = rcx_4;
            return arg2;
        }
    }
    
    *arg2 = -1;
    arg2[1] = 0;
    arg2[2] = 0;
    return arg2;
}

fpos_t* sub_140012360(int64_t* arg1, fpos_t* arg2, void* arg3)
{
    bool cond:0 = !arg1[0x10];
    char* rdi = arg1;
    fpos_t _Position = *(arg3 + 8) + *arg3;
    
    if (!cond:0 && sub_140010100(arg1) && !fsetpos(*(rdi + 0x80), &_Position))
    {
        *(rdi + 0x74) = *(arg3 + 0x10);
        sub_140010540(rdi);
        int64_t rcx_2 = *(rdi + 0x74);
        *arg2 = _Position;
        arg2[1] = 0;
        arg2[2] = rcx_2;
        return arg2;
    }
    
    *arg2 = -1;
    arg2[1] = 0;
    arg2[2] = 0;
    return arg2;
}

int64_t sub_140012410(void* arg1, HANDLE arg2, char** arg3)
{
    uint32_t lpcbNeeded;
    HMODULE lphModule;
    
    if (!K32EnumProcessModules(arg2, &lphModule, 8, &lpcbNeeded))
        return 2;
    
    int64_t rdx_1 = arg3[3];
    char* rax_2 = arg3;
    int64_t rcx_1 = arg3[2];
    
    if (rdx_1 > 0xf)
        rax_2 = *arg3;
    
    if (rcx_1 != 4 || *rax_2 != 0x65757274)
    {
        rax_2 = arg3;
        
        if (rdx_1 > 0xf)
            rax_2 = *arg3;
        
        if (rcx_1 != 4 || *rax_2 != 0x65757254)
        {
            rax_2 = arg3;
            
            if (rdx_1 > 0xf)
                rax_2 = *arg3;
            
            if (rcx_1 != 1 || *rax_2 != 0x31)
            {
                rax_2 = arg3;
                
                if (rdx_1 > 0xf)
                    rax_2 = *arg3;
                
                int32_t r8_1;
                
                if (rcx_1 == 5)
                {
                    int32_t r8 = *rax_2;
                    r8_1 = r8 - 0x736c6166;
                    
                    if (r8 == 0x736c6166)
                        r8_1 = rax_2[4] - 0x65;
                }
                
                if (rcx_1 == 5 && !r8_1)
                    rax_2 = 0;
                else
                {
                    rax_2 = arg3;
                    
                    if (rdx_1 > 0xf)
                        rax_2 = *arg3;
                    
                    int32_t r8_4;
                    
                    if (rcx_1 == 5)
                    {
                        int32_t r8_3 = *rax_2;
                        r8_4 = r8_3 - 0x736c6146;
                        
                        if (r8_3 == 0x736c6146)
                            r8_4 = rax_2[4] - 0x65;
                    }
                    
                    if (rcx_1 == 5 && !r8_4)
                        rax_2 = 0;
                    else
                    {
                        rax_2 = arg3;
                        
                        if (rdx_1 > 0xf)
                            rax_2 = *arg3;
                        
                        if (rcx_1 != 1)
                        {
                            if (!rcx_1)
                                return 8;
                            
                        label_140012533:
                            char* rax_3 = arg3;
                            
                            if (rdx_1 > 0xf)
                                rax_3 = *arg3;
                            
                            if (*rax_3 < 0x30)
                                return 8;
                            
                            char* rax_4;
                            
                            if (rdx_1 <= 0xf)
                                rax_4 = arg3;
                            else
                                rax_4 = *arg3;
                            
                            if (*rax_4 > 0x39)
                                return 8;
                            
                            rax_2 = sub_140012cd0(arg3, nullptr, 0xa);
                        }
                        else
                        {
                            if (*rax_2 != 0x30)
                                goto label_140012533;
                            
                            rax_2 = 0;
                        }
                    }
                }
            }
            else
                rax_2 = 1;
        }
        else
            rax_2 = 1;
    }
    else
        rax_2 = 1;
    
    int64_t lpBaseAddress = *(arg1 + 0xc) + lphModule;
    char buffer = rax_2;
    uint64_t numberOfBytesWritten[0x2];
    
    if (WriteProcessMemory(arg2, lpBaseAddress, &buffer, 1, &numberOfBytesWritten)
            && numberOfBytesWritten[0] == 1)
        return 0;
    
    return 6;
}

int64_t sub_1400125f0(void* arg1, HANDLE arg2, void** arg3)
{
    void var_a8;
    int64_t rax_1 = __security_cookie ^ &var_a8;
    void** _String = arg3;
    uint32_t lpcbNeeded;
    HMODULE lphModule;
    int64_t result;
    
    if (K32EnumProcessModules(arg2, &lphModule, 8, &lpcbNeeded))
    {
        char* var_78;
        int32_t rsi_1;
        
        if (_String[2] <= 2)
        {
        label_140012761:
            int32_t* rax_8 = _errno();
            
            if (_String[3] > 0xf)
                _String = *_String;
            
            *rax_8 = 0;
            rsi_1 = strtol(_String, &var_78, 0xa);
            
            if (_String == var_78)
            {
                std::_Xinvalid_argument("invalid stoi argument");
                /* no return */
            }
            
            if (*rax_8 == 0x22)
            {
                std::_Xout_of_range("stoi argument out of range");
                /* no return */
            }
        }
        else
        {
            void** _String_1 = _String;
            int64_t rcx_1 = _String[3];
            
            if (rcx_1 > 0xf)
                _String_1 = *_String;
            
            if (*_String_1 != 0x30)
                goto label_140012761;
            
            void** _String_2 = _String;
            
            if (rcx_1 > 0xf)
                _String_2 = *_String;
            
            if (tolower(*(_String_2 + 1)) != 0x78)
                goto label_140012761;
            
            int128_t var_58;
            __builtin_memset(&var_58, 0, 0x20);
            void* rax_4 = _String[2];
            
            if (rax_4 < 2)
            {
                sub_140010960();
                /* no return */
            }
            
            char* r8 = -ffffffffffffffff;
            
            if (rax_4 - 2 < -1)
                r8 = rax_4 - 2;
            
            if (_String[3] > 0xf)
                _String = *_String;
            
            sub_140004b90(&var_58, _String + 2, r8);
            rsi_1 = sub_140012d50(&var_58, nullptr, 0x10);
            int64_t var_40;
            
            if (var_40 > 0xf)
            {
                void* rcx_5 = var_58;
                void* r8_1;
                
                if (var_40 + 1 < 0x1000)
                    r8_1 = rcx_5;
                else
                {
                    r8_1 = *(rcx_5 - 8);
                    
                    if (rcx_5 - r8_1 - 8 > 0x1f)
                        trap(0xd);
                }
                
                sub_140014cdc(r8_1);
            }
        }
        
        var_78 = rsi_1;
        uint64_t numberOfBytesWritten;
        
        if (!WriteProcessMemory(arg2, *(arg1 + 0xc) + lphModule, &var_78, 4, &numberOfBytesWritten)
                || numberOfBytesWritten != 4)
            result = 6;
        else
            result = 0;
    }
    else
        result = 2;
    
    __security_check_cookie(rax_1 ^ &var_a8);
    return result;
}

int64_t sub_1400127f0(void* arg1, HANDLE arg2, char* arg3)
{
    void var_a8;
    int64_t rax_1 = __security_cookie ^ &var_a8;
    char* _String = arg3;
    uint32_t lpcbNeeded;
    HMODULE lphModule;
    int64_t result;
    
    if (K32EnumProcessModules(arg2, &lphModule, 8, &lpcbNeeded))
    {
        uint64_t var_68;
        char buffer_1;
        
        if (*(_String + 0x10) <= 2)
        {
        label_140012962:
            int32_t* rax_8 = _errno();
            
            if (*(_String + 0x18) > 0xf)
                _String = *_String;
            
            *rax_8 = 0;
            buffer_1 = strtol(_String, &var_68, 0xa);
            
            if (_String == var_68)
            {
                std::_Xinvalid_argument("invalid stoi argument");
                /* no return */
            }
            
            if (*rax_8 == 0x22)
            {
                std::_Xout_of_range("stoi argument out of range");
                /* no return */
            }
        }
        else
        {
            char* _String_1 = _String;
            int64_t rcx_1 = *(_String + 0x18);
            
            if (rcx_1 > 0xf)
                _String_1 = *_String;
            
            if (*_String_1 != 0x30)
                goto label_140012962;
            
            char* _String_2 = _String;
            
            if (rcx_1 > 0xf)
                _String_2 = *_String;
            
            if (tolower(_String_2[1]) != 0x78)
                goto label_140012962;
            
            int128_t var_58;
            __builtin_memset(&var_58, 0, 0x20);
            void* rax_4 = *(_String + 0x10);
            
            if (rax_4 < 2)
            {
                sub_140010960();
                /* no return */
            }
            
            char* r8 = -ffffffffffffffff;
            
            if (rax_4 - 2 < -1)
                r8 = rax_4 - 2;
            
            if (*(_String + 0x18) > 0xf)
                _String = *_String;
            
            sub_140004b90(&var_58, &_String[2], r8);
            buffer_1 = sub_140012d50(&var_58, nullptr, 0x10);
            int64_t var_40;
            
            if (var_40 > 0xf)
            {
                void* rcx_5 = var_58;
                void* r8_1;
                
                if (var_40 + 1 < 0x1000)
                    r8_1 = rcx_5;
                else
                {
                    r8_1 = *(rcx_5 - 8);
                    
                    if (rcx_5 - r8_1 - 8 > 0x1f)
                        trap(0xd);
                }
                
                sub_140014cdc(r8_1);
            }
        }
        
        char buffer = buffer_1;
        
        if (!WriteProcessMemory(arg2, *(arg1 + 0xc) + lphModule, &buffer, 1, &var_68)
                || var_68 != 1)
            result = 6;
        else
            result = 0;
    }
    else
        result = 2;
    
    __security_check_cookie(rax_1 ^ &var_a8);
    return result;
}

int64_t sub_1400129f0(void* arg1, HANDLE arg2, void** arg3)
{
    void** lpBuffer = arg3;
    HMODULE lphModule;
    void lpcbNeeded;
    
    if (!K32EnumProcessModules(arg2, &lphModule, 8, &lpcbNeeded))
        return 2;
    
    int64_t lpBaseAddress_1 = *(arg1 + 0xc) + lphModule;
    uint64_t var_40;
    int64_t buffer;
    
    if (ReadProcessMemory(arg2, lpBaseAddress_1, &buffer, 0x18, &var_40) && var_40 == 0x18)
    {
        uint64_t rdi_1 = lpBuffer[2];
        int64_t var_20;
        
        if (rdi_1 <= var_20)
        {
            int64_t lpBaseAddress = buffer;
            
            if (lpBaseAddress)
            {
                if (lpBuffer[3] > 0xf)
                    lpBuffer = *lpBuffer;
                
                if (WriteProcessMemory(arg2, lpBaseAddress, lpBuffer, rdi_1 + 1, &var_40)
                    && var_40 == rdi_1 + 1)
                {
                    var_40 = rdi_1;
                    uint64_t numberOfBytesWritten;
                    
                    if (WriteProcessMemory(arg2, lpBaseAddress_1 + 8, &var_40, 8, 
                            &numberOfBytesWritten) && numberOfBytesWritten == 8)
                        return 0;
                }
            }
        }
    }
    
    return 6;
}

uint64_t sub_140012b20(int64_t* arg1, int64_t arg2)
{
    int64_t* i = data_1400218b0;
    int64_t r15 = data_1400218b8;
    int32_t rdi = 1;
    
    for (; i != r15; i = &i[1])
    {
        HANDLE rsi_1 = *i;
        void* rax_1 = sub_1400110d0(rsi_1);
        
        if (rax_1)
        {
            int32_t arg_18;
            struct FVarDescriptor::FVarDescriptorBool::VTable** rax_2 =
                sub_1400112f0(rsi_1, rax_1, arg1, &arg_18);
            
            if (rax_2)
            {
                (*rax_2)->_purecall(rax_2, rsi_1, arg2);
                /* no return */
            }
            
            rdi = arg_18;
        }
        else
            rdi = 3;
    }
    
    return rdi;
}

class std::streambuf* sub_140012bf0(class std::streambuf* arg1, char* arg2, uint64_t arg3)
{
    int32_t _Mode;
    
    if (!arg2)
        _Mode = 4;
    
    if (arg2 || arg3)
        _Mode = 0;
    
    FILE* _Stream = *(arg1 + 0x80);
    
    if (_Stream && !setvbuf(_Stream, arg2, _Mode, arg3))
    {
        FILE* _Stream_1 = *(arg1 + 0x80);
        *(arg1 + 0x7c) = 1;
        *(arg1 + 0x71) = 0;
        std::streambuf::_Init();
        
        if (_Stream_1)
        {
            char** _Base = nullptr;
            char** _Pointer = nullptr;
            int32_t* _Count = nullptr;
            _get_stream_buffer_pointers(_Stream_1, &_Base, &_Pointer, &_Count);
            int32_t* _Count_1 = _Count;
            char** _Pointer_1 = _Pointer;
            char** _Base_1 = _Base;
            std::streambuf::_Init(arg1, _Base_1, _Pointer_1, _Count_1, _Base_1, _Pointer_1, 
                _Count_1);
        }
        
        *(arg1 + 0x80) = _Stream_1;
        *(arg1 + 0x74) = data_140021940;
        *(arg1 + 0x68) = 0;
        return arg1;
    }
    
    return 0;
}

int64_t sub_140012cd0(int64_t* arg1, void** arg2, int32_t arg3)
{
    int64_t* _String = arg1;
    int32_t* rax = _errno();
    
    if (_String[3] > 0xf)
        _String = *_String;
    
    *rax = 0;
    int64_t _EndPtr;
    int64_t result = strtol(_String, &_EndPtr, arg3);
    int64_t _EndPtr_1 = _EndPtr;
    
    if (_String == _EndPtr_1)
    {
        std::_Xinvalid_argument("invalid stoi argument");
        /* no return */
    }
    
    if (*rax == 0x22)
    {
        std::_Xout_of_range("stoi argument out of range");
        /* no return */
    }
    
    if (arg2)
        *arg2 = _EndPtr_1 - _String;
    
    return result;
}

int64_t sub_140012d50(int64_t* arg1, void** arg2, int32_t arg3)
{
    int64_t* _String = arg1;
    int32_t* rax = _errno();
    
    if (_String[3] > 0xf)
        _String = *_String;
    
    *rax = 0;
    int64_t _EndPtr;
    int64_t result = strtol(_String, &_EndPtr, arg3);
    int64_t _EndPtr_1 = _EndPtr;
    
    if (_String == _EndPtr_1)
    {
        std::_Xinvalid_argument("invalid stol argument");
        /* no return */
    }
    
    if (*rax == 0x22)
    {
        std::_Xout_of_range("stol argument out of range");
        /* no return */
    }
    
    if (arg2)
        *arg2 = _EndPtr_1 - _String;
    
    return result;
}

char** sub_140012dd0(void** arg1, char** arg2, int64_t arg3, char* arg4)
{
    __builtin_memset(arg2, 0, 0x20);
    int64_t rax = arg1[2];
    
    if (rax < arg3)
    {
        sub_140010960();
        /* no return */
    }
    
    char* rax_1 = rax - arg3;
    
    if (rax_1 < arg4)
        arg4 = rax_1;
    
    if (arg1[3] > 0xf)
        arg1 = *arg1;
    
    sub_140004b90(arg2, arg1 + arg3, arg4);
    return arg2;
}

uint64_t sub_140012e30(int64_t* arg1)
{
    if (arg1[0x10] && (*(*arg1 + 0x18))(arg1, 0xffffffff) != 0xffffffff)
    {
        int32_t rcx_1;
        rcx_1 = fflush(arg1[0x10]) >= 0;
        return rcx_1 - 1;
    }
    
    return 0;
}

char* sub_140012e80(char* arg1, uint32_t arg2)
{
    void var_58;
    int64_t rax_1 = __security_cookie ^ &var_58;
    char* var_30 = arg1;
    uint32_t i_2 = arg2;
    void var_13;
    char* r10 = &var_13;
    
    if (arg2 >= 0)
    {
        uint32_t i;
        
        do
        {
            r10 -= 1;
            i = i_2 / 0xa;
            i_2 -= i * 0xa;
            i_2 += 0x30;
            *r10 = i_2;
            i_2 = i;
        } while (i);
    }
    else
    {
        int32_t i_3 = -(i_2);
        int32_t i_1;
        
        do
        {
            r10 -= 1;
            i_1 = i_3 / 0xa;
            i_3 -= i_1 * 0xa;
            i_3 += 0x30;
            *r10 = i_3;
            i_3 = i_1;
        } while (i_1);
        r10 -= 1;
        *r10 = 0x2d;
    }
    
    sub_1400010f0(arg1, r10, &var_13);
    __security_check_cookie(rax_1 ^ &var_58);
    return arg1;
}

uint64_t sub_140012f50(class std::basic_streambuf<unsigned short>* arg1)
{
    void var_a8;
    int64_t rax_1 = __security_cookie ^ &var_a8;
    class std::streambuf* rdi = arg1;
    uint16_t* rax_2 = std::streambuf::gptr(arg1);
    char* rax_3;
    uint16_t* rax_4;
    
    if (rax_2)
    {
        rax_3 = std::streambuf::egptr();
        rax_4 = std::streambuf::gptr(rdi);
    }
    
    uint64_t result;
    
    if (rax_2 && rax_4 < rax_3)
        result = *std::streambuf::_Gninc(rdi);
    else if (*(rdi + 0x80))
    {
        if (std::streambuf::eback() == rdi + 0x70)
        {
            char* rdx_1 = *(rdi + 0x88);
            std::streambuf::setg(rdi, rdx_1, rdx_1);
        }
        
        uint32_t rbx_2;
        
        if (*(rdi + 0x68))
        {
            int128_t var_50 = {0};
            void* var_40_1 = nullptr;
            int64_t var_38_1 = 0xf;
            var_50 = 0;
            int32_t rax_8 = fgetc(*(rdi + 0x80));
            char r8_2 = rax_8;
            
            if (rax_8 == 0xffffffff)
            {
            label_14001315d:
                rbx_2 = -1;
            }
            else
            {
                while (true)
                {
                    void* rcx_6 = var_40_1;
                    
                    if (rcx_6 >= var_38_1)
                        sub_140004f10(&var_50, 1, 0, r8_2);
                    else
                    {
                        var_40_1 = rcx_6 + 1;
                        int128_t* rax_10 = &var_50;
                        
                        if (var_38_1 > 0xf)
                            rax_10 = var_50;
                        
                        *(rax_10 + rcx_6) = r8_2;
                        *(rax_10 + rcx_6 + 1) = 0;
                    }
                    
                    int128_t* rcx_8 = &var_50;
                    
                    if (var_38_1 > 0xf)
                        rcx_8 = var_50;
                    
                    char* _First1 = &var_50;
                    
                    if (var_38_1 > 0xf)
                        _First1 = var_50;
                    
                    char _First2;
                    wchar32 _Last2;
                    char* _Mid1;
                    wchar32* _Mid2;
                    int32_t rax_11 = std::codecvt<char, char, struct _Mbstatet>::in(*(rdi + 0x68), 
                        rdi + 0x74, _First1, var_40_1 + rcx_8, &_Mid1, &_First2, &_Last2, &_Mid2);
                    
                    if (rax_11 && rax_11 != 1)
                    {
                        if (rax_11 != 3)
                            goto label_14001315d;
                        
                        char* rax_18 = &var_50;
                        
                        if (var_38_1 > 0xf)
                            rax_18 = var_50;
                        
                        rbx_2 = *rax_18;
                        break;
                    }
                    
                    int128_t* rax_13 = &var_50;
                    
                    if (_Mid2 != &_First2)
                    {
                        if (var_38_1 > 0xf)
                            rax_13 = var_50;
                        
                        char* _Mid1_1 = _Mid1;
                        void* rbx_6 = var_40_1 - _Mid1_1 + rax_13;
                        
                        if (rbx_6 > 0)
                        {
                            while (true)
                            {
                                rbx_6 -= 1;
                                ungetc(*(rbx_6 + _Mid1_1), *(rdi + 0x80));
                                
                                if (rbx_6 <= 0)
                                    break;
                                
                                _Mid1_1 = _Mid1;
                            }
                        }
                        
                        rbx_2 = _First2;
                        break;
                    }
                    
                    if (var_38_1 > 0xf)
                        rax_13 = var_50;
                    
                    void* r9_5 = _Mid1 - rax_13;
                    
                    if (var_40_1 < r9_5)
                        r9_5 = var_40_1;
                    
                    int128_t* rcx_10 = &var_50;
                    
                    if (var_38_1 > 0xf)
                        rcx_10 = var_50;
                    
                    void* rbx_4 = var_40_1 - r9_5;
                    memmove(rcx_10, r9_5 + rcx_10, rbx_4 + 1);
                    var_40_1 = rbx_4;
                    int32_t rax_14 = fgetc(*(rdi + 0x80));
                    r8_2 = rax_14;
                    
                    if (rax_14 == 0xffffffff)
                        goto label_14001315d;
                }
            }
            
            if (var_38_1 > 0xf)
            {
                void* rax_15 = var_50;
                void* rcx_12;
                
                if (var_38_1 + 1 < 0x1000)
                    rcx_12 = rax_15;
                else
                {
                    rcx_12 = *(rax_15 - 8);
                    
                    if (rax_15 - rcx_12 - 8 > 0x1f)
                        trap(0xd);
                }
                
                sub_140014cdc(rcx_12);
            }
        }
        else
        {
            int32_t rax_7 = fgetc(*(rdi + 0x80));
            rbx_2 = -1;
            
            if (rax_7 != 0xffffffff)
                rbx_2 = rax_7;
        }
        
        result = rbx_2;
    }
    else
        result = 0xffffffff;
    
    __security_check_cookie(rax_1 ^ &var_a8);
    return result;
}

uint64_t sub_140013230(class std::basic_streambuf<unsigned short>* arg1)
{
    if (std::streambuf::gptr(arg1))
    {
        char* rax_1 = std::streambuf::egptr();
        
        if (std::streambuf::gptr(arg1) < rax_1)
            return *std::streambuf::gptr(arg1);
    }
    
    int32_t result = arg1->vtable->uflow(arg1);
    
    if (result == 0xffffffff)
        return result;
    
    arg1->vtable->pbackfail(arg1, result);
    return result;
}

char const* const sub_1400132b0(void* arg1)
{
    char* result = *(arg1 + 8);
    
    if (result)
        return result;
    
    return "Unknown exception";
}

int64_t sub_1400132d0(char* arg1, int64_t arg2, int64_t arg3)
{
    int64_t _Buffer = arg2;
    class std::basic_streambuf<unsigned short>* r14 = arg1;
    
    if (arg3 <= 0)
        return 0;
    
    if (*(arg1 + 0x68))
        /* tailcall */
        return std::streambuf::xsgetn(arg1, arg2);
    
    int64_t rax_2 = std::streambuf::_Gnavail(arg1);
    int64_t _ElementCount;
    
    if (!rax_2)
        _ElementCount = arg3;
    else
    {
        int64_t rdi_1 = arg3;
        
        if (rax_2 < arg3)
            rdi_1 = rax_2;
        
        memcpy(_Buffer, std::streambuf::gptr(r14), rdi_1);
        _Buffer += rdi_1;
        _ElementCount = arg3 - rdi_1;
        std::streambuf::gbump(r14);
    }
    
    if (*(r14 + 0x80))
    {
        sub_140010540(r14);
        
        if (_ElementCount > 0xfff)
        {
            uint64_t rax_4;
            
            do
            {
                rax_4 = fread(_Buffer, 1, 0xfff, *(r14 + 0x80));
                _ElementCount -= rax_4;
                
                if (rax_4 != 0xfff)
                    return arg3 - _ElementCount;
                
                _Buffer += rax_4;
            } while (_ElementCount > rax_4);
        }
        
        if (_ElementCount)
            _ElementCount -= fread(_Buffer, 1, _ElementCount, *(r14 + 0x80));
    }
    
    return arg3 - _ElementCount;
}

int64_t sub_140013400(class std::streambuf* arg1, char* arg2, int64_t arg3)
{
    int64_t _ElementCount = arg3;
    char* _Buffer = arg2;
    
    if (*(arg1 + 0x68))
        /* tailcall */
        return std::streambuf::xsputn(arg1, arg2, arg3);
    
    int64_t _ElementCount_2 = _ElementCount;
    int64_t _ElementCount_3 = std::streambuf::_Pnavail();
    int64_t _ElementCount_1 = _ElementCount_3;
    
    if (_ElementCount > 0)
    {
        if (_ElementCount_3 <= 0)
            goto label_140013489;
        
        if (_ElementCount < _ElementCount_3)
            _ElementCount_1 = _ElementCount;
        
        memcpy(std::streambuf::pptr(), _Buffer, _ElementCount_1);
        _ElementCount -= _ElementCount_1;
        std::streambuf::pbump(arg1, _ElementCount_1);
        
        if (_ElementCount > 0)
        {
            _Buffer = &_Buffer[_ElementCount_1];
        label_140013489:
            FILE* _Stream = *(arg1 + 0x80);
            
            if (_Stream)
                _ElementCount -= fwrite(_Buffer, 1, _ElementCount, _Stream);
        }
    }
    
    return _ElementCount_2 - _ElementCount;
}

uint64_t main(HINSTANCE arg1, int64_t arg2, char* arg3, enum SHOW_WINDOW_CMD arg4)
{
    void var_168;
    int64_t rax_1 = __security_cookie ^ &var_168;
    
    if (!arg3)
        goto label_140013702;
    
    uint64_t rax_2 = strlen(arg3);
    
    if (!rax_2)
        goto label_140013702;
    
    int128_t var_78;
    __builtin_memset(&var_78, 0, 0x20);
    sub_140004b90(&var_78, arg3, rax_2);
    int64_t var_60;
    int64_t r9 = var_60;
    int128_t* rax_3 = &var_78;
    int128_t* rcx_2 = var_78;
    void* var_68;
    void* rdx_1 = var_68;
    
    if (r9 > 0xf)
        rax_3 = rcx_2;
    
    if (*rax_3 == 0x22)
    {
        int128_t* rax_4 = &var_78;
        
        if (r9 > 0xf)
            rax_4 = rcx_2;
        
        if (*(rdx_1 - 1 + rax_4) == 0x22)
        {
            int128_t var_58;
            __builtin_memset(&var_58, 0, 0x20);
            
            if (rdx_1 < 1)
            {
                sub_140010960();
                /* no return */
            }
            
            char* r8_1 = rdx_1 - 2;
            int128_t* rdx_2 = &var_78;
            
            if (rdx_1 - 1 < r8_1)
                r8_1 = rdx_1 - 1;
            
            if (r9 > 0xf)
                rdx_2 = rcx_2;
            
            sub_140004b90(&var_58, rdx_2 + 1, r8_1);
            
            if (var_60 > 0xf)
            {
                void* rax_5 = var_78;
                void* rcx_4;
                
                if (var_60 + 1 < 0x1000)
                    rcx_4 = rax_5;
                else
                {
                    rcx_4 = *(rax_5 - 8);
                    
                    if (rax_5 - rcx_4 - 8 > 0x1f)
                        trap(0xd);
                }
                
                sub_140014cdc(rcx_4);
            }
            
            int64_t var_48;
            uint128_t zmm1 = var_48;
            int128_t zmm2 = var_58;
            rdx_1 = zmm1;
            rcx_2 = zmm2;
            r9 = _mm_bsrli_si128(zmm1, 8);
            var_78 = zmm2;
            var_68 = zmm1;
        }
    }
    
    int128_t* rdi_1 = &var_78;
    
    if (r9 > 0xf)
        rdi_1 = rcx_2;
    
    if (rdx_1 < 5)
        goto label_1400136c1;
    
    uint8_t (* rbx_1)[0x20] = rdx_1 + rdi_1;
    uint8_t (* rax_8)[0x20] = j_sub_140014970(rdi_1, rbx_1, ".json", 5);
    uint64_t result;
    
    if (rax_8 == rbx_1 || rax_8 - rdi_1 == -1)
    {
        r9 = var_60;
        rcx_2 = var_78;
    label_1400136c1:
        
        if (r9 <= 0xf)
            goto label_140013702;
        
        int128_t* rax_10;
        
        if (r9 + 1 < 0x1000)
            rax_10 = rcx_2;
        else
        {
            rax_10 = *(rcx_2 - 8);
            
            if (rcx_2 - rax_10 - 8 > 0x1f)
                trap(0xd);
        }
        
        sub_140014cdc(rax_10);
    label_140013702:
        int32_t picce = 8;
        int32_t var_104_1 = 0x21;
        InitCommonControlsEx(&picce);
        WNDCLASSW wndClass;
        wndClass.style = 0;
        wndClass.lpfnWndProc = sub_14000ed50;
        wndClass.cbClsExtra = 0;
        wndClass.cbWndExtra = 0;
        wndClass.lpszMenuName = 0;
        wndClass.hInstance = arg1;
        wndClass.lpszClassName = u"EnhancedRobloxFastFlagInjectorGUI";
        wndClass.hbrBackground = 6;
        wndClass.hCursor = LoadCursorA(nullptr, 0x7f00);
        wndClass.hIcon = LoadIconA(nullptr, 0x7f00);
        RegisterClassW(&wndClass);
        HWND hWnd = CreateWindowExW(WS_EX_LEFT, u"EnhancedRobloxFastFlagInjectorGUI", 
            u"[*] Enhanced Roblox FastFlag Injector v2.1", 0xca0000, 0x80000000, 0x80000000, 0x4b0, 
            0x26c, nullptr, nullptr, arg1, 0);
        
        if (hWnd)
        {
            ShowWindow(hWnd, arg4);
            UpdateWindow(hWnd);
            uint128_t zmm0 = {0};
            MSG msg;
            msg.hwnd = zmm0;
            msg.message = *(&zmm0 + 8);
            msg.wParam = zmm0;
            msg.lParam = *(&zmm0 + 8);
            msg.time = zmm0;
            msg.pt.x = *(&zmm0 + 4);
            msg.pt.y = *(&zmm0 + 8);
            
            if (GetMessageA(&msg, nullptr, 0, 0))
            {
                BOOL i;
                
                do
                {
                    TranslateMessage(&msg);
                    DispatchMessageA(&msg);
                    i = GetMessageA(&msg, nullptr, 0, 0);
                } while (i);
            }
        }
        
        result = 0;
    }
    else
    {
        int128_t* rcx_6 = &var_78;
        
        if (var_60 > 0xf)
            rcx_6 = var_78;
        
        int32_t result_1 = sub_140007090(rcx_6);
        
        if (var_60 <= 0xf)
            result = result_1;
        else
        {
            void* rcx_7 = var_78;
            
            if (var_60 + 1 < 0x1000)
            {
                sub_140014cdc(rcx_7);
                result = result_1;
            }
            else
            {
                int64_t r8_2 = *(rcx_7 - 8);
                
                if (rcx_7 - r8_2 - 8 > 0x1f)
                    trap(0xd);
                
                sub_140014cdc(r8_2);
                result = result_1;
            }
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_168);
    return result;
}

int64_t sub_140013860() __pure
{
    return &data_140021910;
}

int64_t sub_140013870(FILE* arg1, char* arg2, int64_t arg3)
{
    char* arg_10 = arg2;
    int64_t _ArgList = arg3;
    int64_t r9;
    int64_t arg_20 = r9;
    return __stdio_common_vfprintf(data_140021910, arg1, arg2, nullptr, &_ArgList);
}

int32_t sscanf_s(char* arg1, char* arg2, int64_t arg3)
{
    char* arg_10 = arg2;
    int64_t _ArgList = arg3;
    int64_t r9;
    int64_t arg_20 = r9;
    int32_t result =
        __stdio_common_vsprintf(data_140021910 | 1, arg1, -1, arg2, nullptr, &_ArgList);
    
    if (result < 0)
        return -1;
    
    return result;
}

int32_t sub_140013920(char* arg1, uint64_t arg2, char* arg3, int64_t arg4)
{
    char* arg_18 = arg3;
    int64_t _ArgList = arg4;
    int32_t result =
        __stdio_common_vsprintf_s(data_140021910, arg1, arg2, arg3, nullptr, &_ArgList);
    
    if (result < 0)
        return -1;
    
    return result;
}

void std::_Lockit::~_Lockit(class std::_Lockit* this)
{
    /* tailcall */
    return std::_Lockit::~_Lockit(this);
}

uint64_t sub_140013980(int32_t (* arg1)[0x4], uint64_t arg2, char* arg3, void* arg4)
{
    void var_298;
    int64_t rax_1 = __security_cookie ^ &var_298;
    char* rdi = arg3;
    int32_t r8 = data_1400210d4;
    uint64_t result_1 = arg2;
    uint64_t result;
    
    if (!(r8 & 4))
    {
        char var_140[0x100];
        memset(&var_140, 0, 0x100);
        int64_t rcx_10 = arg4 + rdi;
        
        while (rdi != rcx_10)
        {
            uint64_t rax_10 = *rdi;
            rdi = &rdi[1];
            var_140[rax_10] = 1;
        }
        
        if (!result_1)
        {
        label_140013b97:
            result = -1;
        }
        else
        {
            while (true)
            {
                uint64_t rax_11 = *(arg1 + result_1 - 1);
                result_1 -= 1;
                
                if (!var_140[rax_11])
                    break;
                
                if (!result_1)
                    goto label_140013b97;
            }
            
            result = result_1;
        }
    }
    else
    {
        int32_t rax_2 = sub_1400148e0(result_1, arg4, r8 >> 5 & 1);
        
        if (rax_2 == 2)
        {
            uint32_t zmm0_1[0x8] = sub_140014780(rdi, arg4);
            uint32_t zmm2_1[0x8] = zmm0_1;
            uint32_t zmm3[0x8];
            
            if (result_1 < 8)
            {
            label_140013a44:
                uint32_t count = result_1 & 7;
                uint32_t rdx_5;
                
                if (count)
                {
                    _mm256_zeroupper();
                    uint8_t var_40[0x8];
                    memcpy(&var_40, arg1, count);
                    zmm3 = __vpmovzxbd_ymmqq_memq(var_40);
                    rdx_5 = ~_mm256_movemask_ps(_mm256_sllv_epi32(
                        __vpermd_ymmqq_ymmqq_memqq(_mm256_srli_epi32(zmm3, 5), zmm0_1), 
                        zmm3 & ~data_14001c960)) & ((1 << count) - 1);
                }
                
                if (!count || !rdx_5)
                {
                    result_1 = -1;
                    _mm256_zeroupper();
                }
                else
                {
                    result_1 = 0x1f - _lzcnt_u32(rdx_5);
                    _mm256_zeroupper();
                }
            }
            else
            {
                int256_t zmm4_1 = data_14001c960;
                
                while (true)
                {
                    zmm3 = __vpmovzxbd_ymmqq_memq(*(arg1 + result_1 - 8));
                    result_1 -= 8;
                    uint32_t rax_4 = _mm256_movemask_ps(_mm256_sllv_epi32(
                        _mm256_permutevar8x32_epi32(_mm256_srli_epi32(zmm3, 5), zmm2_1), 
                        zmm3 & ~zmm4_1)) ^ 0xff;
                    
                    if (rax_4)
                    {
                        _mm256_zeroupper();
                        result_1 = result_1 - _lzcnt_u32(rax_4) + 0x1f;
                        break;
                    }
                    
                    zmm2_1 = zmm0_1;
                    
                    if (result_1 < 8)
                        goto label_140013a44;
                }
            }
            result = result_1;
        }
        else if (rax_2 != 1)
            result = sub_140014100(arg1, result_1, rdi, arg4);
        else
        {
            char var_240[0x100];
            memset(&var_240, 0, 0x100);
            void* rcx_7 = arg4 + rdi;
            
            while (rdi != rcx_7)
            {
                uint64_t rax_8 = *rdi;
                rdi = &rdi[1];
                var_240[rax_8] = 1;
            }
            
            if (!result_1)
                goto label_140013b97;
            
            while (true)
            {
                uint64_t rax_9 = *(arg1 + result_1 - 1);
                result_1 -= 1;
                
                if (!var_240[rax_9])
                    break;
                
                if (!result_1)
                    goto label_140013b97;
            }
            
            result = result_1;
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_298);
    return result;
}

uint64_t sub_140013bc0(int32_t (* arg1)[0x4], uint64_t arg2, char* arg3, void* arg4)
{
    void var_298;
    int64_t rax_1 = __security_cookie ^ &var_298;
    char* rdi = arg3;
    int32_t r8 = data_1400210d4;
    uint64_t result_1 = arg2;
    uint64_t result;
    
    if (!(r8 & 4))
    {
        char var_140[0x100];
        memset(&var_140, 0, 0x100);
        int64_t rcx_10 = arg4 + rdi;
        
        while (rdi != rcx_10)
        {
            uint64_t rax_9 = *rdi;
            rdi = &rdi[1];
            var_140[rax_9] = 1;
        }
        
        if (!result_1)
        {
        label_140013dd7:
            result = -1;
        }
        else
        {
            while (true)
            {
                uint64_t rax_10 = *(arg1 + result_1 - 1);
                result_1 -= 1;
                
                if (var_140[rax_10])
                    break;
                
                if (!result_1)
                    goto label_140013dd7;
            }
            
            result = result_1;
        }
    }
    else
    {
        int32_t rax_2 = sub_1400148e0(result_1, arg4, r8 >> 5 & 1);
        
        if (rax_2 == 2)
        {
            uint32_t zmm0_1[0x8] = sub_140014780(rdi, arg4);
            uint32_t zmm2_1[0x8] = zmm0_1;
            uint32_t zmm3[0x8];
            
            if (result_1 < 8)
            {
            label_140013c81:
                uint32_t count = result_1 & 7;
                uint32_t rdx_4;
                
                if (count)
                {
                    _mm256_zeroupper();
                    uint8_t var_40[0x8];
                    memcpy(&var_40, arg1, count);
                    zmm3 = __vpmovzxbd_ymmqq_memq(var_40);
                    rdx_4 = _mm256_movemask_ps(_mm256_sllv_epi32(
                        __vpermd_ymmqq_ymmqq_memqq(_mm256_srli_epi32(zmm3, 5), zmm0_1), 
                        zmm3 & ~data_14001c960)) & ((1 << count) - 1);
                }
                
                if (!count || !rdx_4)
                {
                    result_1 = -1;
                    _mm256_zeroupper();
                }
                else
                {
                    result_1 = 0x1f - _lzcnt_u32(rdx_4);
                    _mm256_zeroupper();
                }
            }
            else
            {
                int256_t zmm4_1 = data_14001c960;
                
                while (true)
                {
                    zmm3 = __vpmovzxbd_ymmqq_memq(*(arg1 + result_1 - 8));
                    result_1 -= 8;
                    int32_t temp0_5 = _mm256_movemask_ps(_mm256_sllv_epi32(
                        _mm256_permutevar8x32_epi32(_mm256_srli_epi32(zmm3, 5), zmm2_1), 
                        zmm3 & ~zmm4_1));
                    
                    if (temp0_5)
                    {
                        _mm256_zeroupper();
                        result_1 = result_1 - _lzcnt_u32(temp0_5) + 0x1f;
                        break;
                    }
                    
                    zmm2_1 = zmm0_1;
                    
                    if (result_1 < 8)
                        goto label_140013c81;
                }
            }
            result = result_1;
        }
        else if (rax_2 != 1)
            result = sub_140014340(arg1, result_1, rdi, arg4);
        else
        {
            char var_240[0x100];
            memset(&var_240, 0, 0x100);
            void* rcx_7 = arg4 + rdi;
            
            while (rdi != rcx_7)
            {
                uint64_t rax_7 = *rdi;
                rdi = &rdi[1];
                var_240[rax_7] = 1;
            }
            
            if (!result_1)
                goto label_140013dd7;
            
            while (true)
            {
                uint64_t rax_8 = *(arg1 + result_1 - 1);
                result_1 -= 1;
                
                if (var_240[rax_8])
                    break;
                
                if (!result_1)
                    goto label_140013dd7;
            }
            
            result = result_1;
        }
    }
    
    __security_check_cookie(rax_1 ^ &var_298);
    return result;
}

void* sub_140013e00(int128_t* arg1, void* arg2, char* arg3, void* arg4)
{
    void var_198;
    int64_t rax_1 = __security_cookie ^ &var_198;
    char* rbx = arg3;
    int32_t rax_2 = sub_1400148e0(arg2, arg4, data_1400210d4 >> 5 & 1);
    void* result;
    void* result_1;
    
    if (rax_2 == 2)
    {
        int32_t zmm0_1[0x8] = sub_140014780(rbx, arg4);
        uint8_t (* rax_3)[0x8] = nullptr;
        uint32_t zmm2_1[0x8] = zmm0_1;
        uint32_t var_160_1[0x8] = zmm0_1;
        void* rbx_2 = arg2 & 0xfffffffffffffff8;
        uint32_t zmm3[0x8];
        
        if (!rbx_2)
        {
        label_140013ec3:
            uint32_t count = arg2 & 7;
            uint32_t rdx_5;
            
            if (count)
            {
                _mm256_zeroupper();
                uint8_t var_40[0x8];
                memcpy(&var_40, rbx_2 + arg1, count);
                zmm3 = __vpmovzxbd_ymmqq_memq(var_40);
                rdx_5 = ~_mm256_movemask_ps(_mm256_sllv_epi32(
                    __vpermd_ymmqq_ymmqq_memqq(_mm256_srli_epi32(zmm3, 5), var_160_1), 
                    zmm3 & ~data_14001c960)) & ((1 << count) - 1);
            }
            
            if (!count || !rdx_5)
            {
                result_1 = -ffffffffffffffff;
                _mm256_zeroupper();
            }
            else
            {
                result_1 = _tzcnt_u32(rdx_5) + rbx_2;
                _mm256_zeroupper();
            }
        }
        else
        {
            int256_t zmm4_1 = data_14001c960;
            
            while (true)
            {
                zmm3 = __vpmovzxbd_ymmqq_memq(*(rax_3 + arg1));
                uint32_t rcx_3 = _mm256_movemask_ps(_mm256_sllv_epi32(
                    _mm256_permutevar8x32_epi32(_mm256_srli_epi32(zmm3, 5), zmm2_1), 
                    zmm3 & ~zmm4_1)) ^ 0xff;
                
                if (rcx_3)
                {
                    _mm256_zeroupper();
                    result_1 = &(*rax_3)[_tzcnt_u32(rcx_3)];
                    break;
                }
                
                zmm2_1 = var_160_1;
                rax_3 = &rax_3[1];
                
                if (rax_3 == rbx_2)
                    goto label_140013ec3;
            }
        }
        result = result_1;
    }
    else if (rax_2 != 1)
    {
        int128_t* rax_7 = sub_140014560(arg1, arg2, rbx, arg4);
        result_1 = -ffffffffffffffff;
        
        if (rax_7 != arg2 + arg1)
            result_1 = rax_7 - arg1;
        
        result = result_1;
    }
    else
    {
        char var_140[0x100];
        memset(&var_140, 0, 0x100);
        void* rcx_7 = arg4 + rbx;
        
        while (rbx != rcx_7)
        {
            uint64_t rax_6 = *rbx;
            rbx = &rbx[1];
            var_140[rax_6] = 1;
        }
        
        result = nullptr;
        
        if (arg2)
        {
            do
            {
                if (!var_140[*(arg1 + result)])
                    goto label_140013fe2;
                
                result += 1;
            } while (result != arg2);
        }
        
        result = -ffffffffffffffff;
    }
label_140013fe2:
    __security_check_cookie(rax_1 ^ &var_198);
    return result;
}

uint8_t (*)[0x20] sub_140014000(uint8_t (* arg1)[0x20], int64_t arg2, char arg3)
{
    char rax_11 = data_1400210d4;
    void* r9_1 = arg2 - arg1;
    void* r10_1 = r9_1 & 0xffffffffffffffe0;
    
    if (!r10_1 || !(rax_11 & 0x20))
    {
        void* r9_3 = r9_1 & 0xfffffffffffffff0;
        
        if (r9_3 && rax_11 & 4)
        {
            void* r10_3 = r9_3 + arg1;
            uint8_t zmm0[0x20];
            zmm0[0] = {0};
            char zmm1[0x20];
            zmm1[0] = arg3;
            zmm1[0] = _mm_shuffle_epi8(zmm1[0], {0});
            
            do
            {
                zmm0[0] = *arg1;
                zmm0[0] = _mm_cmpeq_epi8(zmm0[0], zmm1[0]);
                uint32_t temp0_11 = _mm_movemask_epi8(zmm0[0]);
                
                if (temp0_11)
                {
                    uint64_t rflags;
                    int32_t temp0_12;
                    temp0_12 = _bit_scan_forward(temp0_11);
                    return &(*arg1)[temp0_12];
                }
                
                arg1 = &(*arg1)[0x10];
            } while (arg1 != r10_3);
        }
    }
    else
    {
        void* r10_2 = r10_1 + arg1;
        double zmm3[0x4];
        zmm3[0] = arg3;
        zmm3[0] = __vpshufb_xmmdq_xmmdq_xmmdq(zmm3[0], {0});
        zmm3 = _mm256_insertf128_ps(zmm3, zmm3[0], 1);
        
        while (true)
        {
            uint32_t rax_1 = _mm256_movemask_epi8(__vpcmpeqb_ymmqq_ymmqq_memqq(zmm3, *arg1));
            
            if (!rax_1)
            {
                arg1 = &arg1[1];
                
                if (arg1 != r10_2)
                    continue;
                else
                {
                    uint64_t r9_2 = r9_1 & 0x1c;
                    
                    if (!r9_2)
                        break;
                    
                    uint32_t zmm2[0x8] = *(&data_14001c920 - r9_2);
                    rax_1 = _mm256_movemask_epi8(
                        _mm256_cmpeq_epi8(_mm256_maskload_epi32(zmm2, *arg1), zmm3) & zmm2);
                    
                    if (!rax_1)
                    {
                        arg1 = &(*arg1)[r9_2];
                        break;
                    }
                }
            }
            
            _mm256_zeroupper();
            return &(*arg1)[_tzcnt_u32(rax_1)];
        }
        
        _mm256_zeroupper();
    }
    
    if (arg1 != arg2)
    {
        while (*arg1 != arg3)
        {
            arg1 = &(*arg1)[1];
            
            if (arg1 == arg2)
                break;
        }
    }
    
    return arg1;
}

void* sub_140014100(int32_t (* arg1)[0x4], int64_t arg2, int128_t* arg3, int64_t arg4)
{
    void var_98;
    int64_t rax_1 = __security_cookie ^ &var_98;
    void* rbx = arg1 + arg2;
    uint64_t r15_1 = arg2 & 0xf;
    int128_t* rdi = arg3;
    void* r14 = r15_1 + arg1;
    int32_t var_78[0x4];
    int128_t* rcx = &var_78;
    void* result;
    int32_t zmm6[0x4];
    
    if (arg4 > 0x10)
    {
        uint32_t count = arg4 & 0xf;
        void* rbp_3 = (arg4 & 0xfffffffffffffff0) + rdi;
        memcpy(rcx, rbp_3, count);
        zmm6 = var_78;
        int32_t zmm1[0x4];
        uint32_t zmm2[0x4];
        int32_t zmm3[0x4];
        
        if (rbx != r14)
        {
            int32_t zmm4_1[0x4] = *rdi;
            
            do
            {
                zmm3 = *(rbx - 0x10);
                rbx -= 0x10;
                int128_t* rcx_4 = rdi;
                uint64_t rflags_3;
                int32_t temp0_3[0x4];
                temp0_3 = _mm_cmpestrm(zmm4_1, zmm3, 0x30, 0x10, 0x10);
                zmm2 = temp0_3;
                
                if (rdi != rbp_3)
                {
                    do
                    {
                        zmm1 = *rcx_4;
                        rcx_4 = &rcx_4[1];
                        uint64_t rflags_4;
                        int32_t temp0_4[0x4];
                        temp0_4 = _mm_cmpestrm(zmm1, zmm3, 0x30, 0x10, 0x10);
                        zmm2 = _mm_and_ps(zmm2, temp0_4);
                    } while (rcx_4 != rbp_3);
                }
                
                if (count)
                {
                    uint64_t rflags_5;
                    int32_t temp0_6[0x4];
                    temp0_6 = _mm_cmpestrm(zmm6, zmm3, 0x30, count, 0x10);
                    zmm2 = _mm_and_ps(zmm2, temp0_6);
                }
                
                uint32_t rax_6 = zmm2[0];
                
                if (rax_6)
                {
                    uint64_t rflags_6;
                    int32_t temp0_8;
                    temp0_8 = _bit_scan_reverse(rax_6);
                    
                    if (temp0_8 != 0xffffffff)
                    {
                        result = temp0_8 - arg1 + rbx;
                        goto label_140014324;
                    }
                }
            } while (rbx != r14);
        }
        
        if (!r15_1)
            result = -ffffffffffffffff;
        else
        {
            if (arg2 < 0x10)
            {
                memcpy(&var_78, arg1, arg2);
                zmm3 = var_78;
            }
            else
                zmm3 = *arg1;
            
            uint64_t rflags_7;
            int32_t temp0_9[0x4];
            temp0_9 = _mm_cmpestrm(*rdi, zmm3, 0x30, 0x10, r15_1);
            zmm2 = temp0_9;
            
            while (rdi != rbp_3)
            {
                zmm1 = *rdi;
                rdi = &rdi[1];
                uint64_t rflags_8;
                int32_t temp0_10[0x4];
                temp0_10 = _mm_cmpestrm(zmm1, zmm3, 0x30, 0x10, r15_1);
                zmm2 = _mm_and_ps(zmm2, temp0_10);
            }
            
            if (count)
            {
                uint64_t rflags_9;
                int32_t temp0_12[0x4];
                temp0_12 = _mm_cmpestrm(zmm6, zmm3, 0x30, count, r15_1);
                zmm2 = _mm_and_ps(zmm2, temp0_12);
            }
            
            uint32_t rcx_7 = zmm2[0];
            int32_t result_1 = -1;
            
            if (rcx_7)
            {
                uint64_t rflags_10;
                int32_t result_3;
                result_3 = _bit_scan_reverse(rcx_7);
                result_1 = result_3;
            }
            
            result = result_1;
        }
    }
    else
    {
        memcpy(rcx, rdi, arg4);
        zmm6 = var_78;
        int32_t zmm0_1[0x4];
        
        while (rbx != r14)
        {
            zmm0_1 = *(rbx - 0x10);
            void* temp0_1 = rbx;
            rbx -= 0x10;
            int64_t rflags_1;
            int32_t temp0_2;
            temp0_2 = _mm_cmpestri(zmm6, zmm0_1, 0x70, arg4, 0x10);
            
            if (temp0_1 < 0x10)
            {
                result = temp0_2 + rbx - arg1;
                goto label_140014324;
            }
        }
        
        if (!r15_1)
            result = -ffffffffffffffff;
        else
        {
            if (arg2 < 0x10)
            {
                memcpy(&var_78, arg1, arg2);
                zmm0_1 = var_78;
            }
            else
                zmm0_1 = *arg1;
            
            int64_t rflags_2;
            int32_t result_2;
            result_2 = _mm_cmpestri(zmm6, zmm0_1, 0x70, arg4, r15_1);
            
            result = arg2 >= 0x10 ? -ffffffffffffffff : result_2;
        }
    }
label_140014324:
    __security_check_cookie(rax_1 ^ &var_98);
    return result;
}

void* sub_140014340(int32_t (* arg1)[0x4], void* arg2, int32_t (* arg3)[0x4], int64_t arg4)
{
    void var_a8;
    int64_t rax_1 = __security_cookie ^ &var_a8;
    void* var_88 = arg2;
    uint64_t r15_1 = arg2 & 0xf;
    void* rbx = arg2 + arg1;
    int32_t (* rsi)[0x4] = arg3;
    int32_t result_1 = -1;
    void* r12 = r15_1 + arg1;
    void* result;
    int32_t zmm6[0x4];
    
    if (arg4 > 0x10)
    {
        uint32_t count = arg4 & 0xf;
        void* r14_3 = (arg4 & 0xfffffffffffffff0) + rsi;
        int32_t var_78[0x4];
        memcpy(&var_78, r14_3, count);
        zmm6 = var_78;
        int32_t zmm1[0x4];
        
        while (rbx != r12)
        {
            zmm1 = *(rbx - 0x10);
            void* temp0_2 = rbx;
            rbx -= 0x10;
            bool cond:0_1 = temp0_2 >= 0x10;
            int32_t r9 = -1;
            int32_t (* r8_3)[0x4] = rsi;
            
            do
            {
                int64_t rflags_3;
                int32_t temp0_3;
                temp0_3 = _mm_cmpestri(*r8_3, zmm1, 0x40, 0x10, 0x10);
                
                if (!cond:0_1 && temp0_3 > r9)
                    r9 = temp0_3;
                
                r8_3 = &r8_3[1];
                cond:0_1 = r8_3 >= r14_3;
            } while (r8_3 != r14_3);
            
            if (count)
            {
                int64_t rflags_4;
                int32_t temp0_4;
                temp0_4 = _mm_cmpestri(zmm6, zmm1, 0x40, count, 0x10);
                
                if (count < 0 && temp0_4 > r9)
                    r9 = temp0_4;
            }
            
            if (r9 != 0xffffffff)
            {
                result = r9 - arg1 + rbx;
                goto label_140014538;
            }
        }
        
        if (!r15_1)
            result = -ffffffffffffffff;
        else
        {
            void* r8_4 = var_88;
            bool cond:2_1 = r8_4 >= 0x10;
            
            if (r8_4 < 0x10)
            {
                memcpy(&var_78, arg1, r8_4);
                zmm1 = var_78;
            }
            else
                zmm1 = *arg1;
            
            do
            {
                int64_t rflags_5;
                int32_t result_3;
                result_3 = _mm_cmpestri(*rsi, zmm1, 0x40, 0x10, r15_1);
                
                if (!cond:2_1 && result_3 > result_1)
                    result_1 = result_3;
                
                rsi = &rsi[1];
                cond:2_1 = rsi >= r14_3;
            } while (rsi != r14_3);
            
            if (count)
            {
                int64_t rflags_6;
                int32_t result_4;
                result_4 = _mm_cmpestri(zmm6, zmm1, 0x40, count, r15_1);
                
                if (count < 0 && result_4 > result_1)
                    result_1 = result_4;
            }
            
            result = result_1;
        }
    }
    else
    {
        memcpy(&var_88, rsi, arg4);
        zmm6 = var_88;
        int32_t zmm0_1[0x4];
        
        while (rbx != r12)
        {
            zmm0_1 = *(rbx - 0x10);
            void* temp1_1 = rbx;
            rbx -= 0x10;
            int64_t rflags_1;
            int32_t temp0_1;
            temp0_1 = _mm_cmpestri(zmm6, zmm0_1, 0x40, arg4, 0x10);
            
            if (temp1_1 < 0x10)
            {
                result = temp0_1 + rbx - arg1;
                goto label_140014538;
            }
        }
        
        if (!r15_1)
            result = -ffffffffffffffff;
        else
        {
            if (arg2 < 0x10)
            {
                memcpy(&var_88, arg1, arg2);
                zmm0_1 = var_88;
            }
            else
                zmm0_1 = *arg1;
            
            int64_t rflags_2;
            int32_t result_2;
            result_2 = _mm_cmpestri(zmm6, zmm0_1, 0x40, arg4, r15_1);
            
            result = arg2 >= 0x10 ? -ffffffffffffffff : result_2;
        }
    }
label_140014538:
    __security_check_cookie(rax_1 ^ &var_a8);
    return result;
}

int128_t* sub_140014560(int128_t* arg1, int64_t arg2, int32_t (* arg3)[0x4], int64_t arg4)
{
    void var_88;
    int64_t rax_1 = __security_cookie ^ &var_88;
    int128_t* result_1 = arg1;
    void* r15_2 = (arg2 & 0xfffffffffffffff0) + arg1;
    int32_t var_68[0x4];
    int128_t* rcx = &var_68;
    int32_t rdi = arg2;
    int128_t* result;
    int32_t zmm6[0x4];
    
    if (arg4 > 0x10)
    {
        void* rbp_3 = (arg4 & 0xfffffffffffffff0) + arg3;
        uint32_t count = arg4 & 0xf;
        memcpy(rcx, rbp_3, count);
        zmm6 = var_68;
        int32_t* r14_1 = &arg3[1];
        int32_t zmm1[0x4];
        uint32_t zmm2[0x4];
        int32_t zmm3[0x4];
        
        if (result_1 == r15_2)
        {
        label_1400146bf:
            uint32_t count_1 = rdi & 0xf;
            
            if (count_1)
            {
                memcpy(&var_68, result_1, count_1);
                zmm3 = var_68;
                uint64_t rflags_7;
                int32_t temp0_9[0x4];
                temp0_9 = _mm_cmpestrm(*arg3, zmm3, 0x30, 0x10, count_1);
                zmm2 = temp0_9;
                
                while (r14_1 != rbp_3)
                {
                    zmm1 = *r14_1;
                    r14_1 = &r14_1[4];
                    uint64_t rflags_8;
                    int32_t temp0_10[0x4];
                    temp0_10 = _mm_cmpestrm(zmm1, zmm3, 0x30, 0x10, count_1);
                    zmm2 = _mm_and_ps(zmm2, temp0_10);
                }
                
                if (count)
                {
                    uint64_t rflags_9;
                    int32_t temp0_12[0x4];
                    temp0_12 = _mm_cmpestrm(zmm6, zmm3, 0x30, count, count_1);
                    zmm2 = _mm_and_ps(zmm2, temp0_12);
                }
                
                uint32_t rax_9 = zmm2[0];
                
                if (rax_9)
                {
                    uint64_t rflags_10;
                    uint32_t count_2;
                    count_2 = _bit_scan_forward(rax_9);
                    
                    if (count_1 > count_2)
                        count_1 = count_2;
                }
                
                result_1 += count_1;
            }
            
            result = result_1;
        }
        else
        {
            int32_t zmm4_1[0x4] = *arg3;
            
            while (true)
            {
                zmm3 = *result_1;
                int32_t* rcx_3 = r14_1;
                uint64_t rflags_3;
                uint32_t temp0_3[0x4];
                temp0_3 = _mm_cmpestrm(zmm4_1, zmm3, 0x30, 0x10, 0x10);
                zmm2 = temp0_3;
                
                if (r14_1 != rbp_3)
                {
                    do
                    {
                        zmm1 = *rcx_3;
                        rcx_3 = &rcx_3[4];
                        uint64_t rflags_4;
                        int32_t temp0_4[0x4];
                        temp0_4 = _mm_cmpestrm(zmm1, zmm3, 0x30, 0x10, 0x10);
                        zmm2 = _mm_and_ps(zmm2, temp0_4);
                    } while (rcx_3 != rbp_3);
                }
                
                if (count)
                {
                    uint64_t rflags_5;
                    int32_t temp0_6[0x4];
                    temp0_6 = _mm_cmpestrm(zmm6, zmm3, 0x30, count, 0x10);
                    zmm2 = _mm_and_ps(zmm2, temp0_6);
                }
                
                uint32_t rax_6 = zmm2[0];
                
                if (rax_6)
                {
                    uint64_t rflags_6;
                    int32_t temp0_8;
                    temp0_8 = _bit_scan_forward(rax_6);
                    
                    if (temp0_8 < 0x10 && temp0_8 != 0x10)
                    {
                        result = temp0_8 + result_1;
                        break;
                    }
                }
                
                result_1 = &result_1[1];
                
                if (result_1 == r15_2)
                    goto label_1400146bf;
            }
        }
    }
    else
    {
        memcpy(rcx, arg3, arg4);
        zmm6 = var_68;
        bool cond:1_1 = result_1 < r15_2;
        
        if (result_1 == r15_2)
        {
        label_1400145db:
            uint64_t rdi_1 = rdi & 0xf;
            
            if (!rdi_1)
                result = result_1;
            else
            {
                memcpy(&var_68, result_1, rdi_1);
                int64_t rflags_2;
                int32_t temp0_2;
                temp0_2 = _mm_cmpestri(zmm6, var_68, 0x30, arg4, rdi_1);
                
                result = rdi_1 < 0 ? temp0_2 + result_1 : result_1 + rdi_1;
            }
        }
        else
        {
            int32_t temp0_1;
            
            while (true)
            {
                int64_t rflags_1;
                temp0_1 = _mm_cmpestri(zmm6, *result_1, 0x30, arg4, 0x10);
                
                if (cond:1_1)
                    break;
                
                result_1 = &result_1[1];
                cond:1_1 = result_1 < r15_2;
                
                if (result_1 == r15_2)
                    goto label_1400145db;
            }
            
            result = temp0_1 + result_1;
        }
    }
    __security_check_cookie(rax_1 ^ &var_88);
    return result;
}

uint64_t sub_140014780(char* arg1, int64_t arg2)
{
    void var_158;
    uint64_t result = __security_cookie ^ &var_158;
    uint64_t result_1 = result;
    void* rdi = &arg1[arg2];
    char* rbx = arg1;
    char zmm1[0x20];
    
    if (arg2 > 0x14)
    {
        char var_120[0x20];
        memset(&var_120, 0, 0x100);
        
        while (rbx != rdi)
        {
            uint64_t rax_1 = *rbx;
            rbx = &rbx[1];
            var_120[rax_1] = 0xff;
        }
        
        double var_40[0x4];
        uint32_t temp0_3 = _mm256_movemask_epi8(var_40);
        double var_80[0x4];
        uint32_t temp0_4 = _mm256_movemask_epi8(var_80);
        double var_c0[0x4];
        uint32_t temp0_5 = _mm256_movemask_epi8(var_c0);
        double var_100[0x4];
        uint32_t temp0_6 = _mm256_movemask_epi8(var_100);
        char var_60[0x20];
        uint32_t temp0_7 = _mm256_movemask_epi8(var_60);
        char var_a0[0x20];
        uint32_t temp0_8 = _mm256_movemask_epi8(var_a0);
        char var_e0[0x20];
        uint32_t temp0_9 = _mm256_movemask_epi8(var_e0);
        zmm1 = var_120;
        var_100[0] = temp0_8;
        var_100[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(var_100[0], temp0_4, 1);
        var_100[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(var_100[0], temp0_7, 2);
        result = _mm256_movemask_epi8(zmm1);
        uint64_t zmm2[0x4];
        zmm2[0] = result;
        zmm2[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(zmm2[0], temp0_6, 1);
        zmm2[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(zmm2[0], temp0_9, 2);
        zmm2[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(zmm2[0], temp0_5, 3);
        var_100[0] = __vpinsrd_xmmdq_xmmdq_gpr32d_immb(var_100[0], temp0_3, 3);
        _mm256_insertf128_ps(zmm2, var_100[0], 1);
    }
    else
    {
        int256_t zmm0;
        zmm0 = {0};
        
        if (arg1 != rdi)
        {
            do
            {
                uint32_t rdx = *rbx;
                rbx = &rbx[1];
                result = 1 << (rdx >> 3 & 0x18);
                zmm1[0] = result;
                uint64_t temp0_1[0x4] = _mm256_cvtepu8_epi64(zmm1[0]);
                zmm1[0] = rdx & 0x3f;
                zmm0 |= _mm256_sll_epi64(temp0_1, zmm1[0]);
            } while (rbx != rdi);
        }
    }
    __security_check_cookie(result_1 ^ &var_158);
    return result;
}

uint64_t sub_1400148e0(int64_t arg1, int64_t arg2, char arg3) __pure
{
    if (arg3 && arg1 > 0x30)
    {
        if (arg2 <= 0x10)
        {
            int32_t rax;
            rax = arg1 > 0x3e8;
            return rax * 2;
        }
        
        if (arg2 > 0x30)
            return 2;
        
        int32_t rax_2;
        rax_2 = arg1 > 0x50;
        return rax_2 * 2;
    }
    
    int64_t result = 0;
    
    if (arg2 > 0x20)
    {
        if (arg2 <= 0x30)
        {
            result = arg1 > 0x1a0;
            return result;
        }
        
        if (arg2 <= 0x40)
        {
            result = arg1 > 0xe0;
            return result;
        }
        
        if (arg2 <= 0x50)
        {
            result = arg1 > 0x80;
            return result;
        }
        
        if (arg2 <= 0x21c)
        {
            result = arg1 > 0x30;
            return result;
        }
        
        result = arg1 > 0x20;
    }
    
    return result;
}

uint8_t (*)[0x20] sub_140014970(uint8_t (* arg1)[0x20], uint8_t (* arg2)[0x20], char* arg3, int64_t arg4)
{
    void var_78;
    int64_t rax_1 = __security_cookie ^ &var_78;
    uint8_t (* i)[0x20] = arg1;
    uint8_t (* result)[0x20];
    
    if (!arg4)
        result = arg1;
    else if (arg4 != 1)
    {
        int64_t rcx_1 = arg2 - i;
        int32_t zmm6[0x4];
        int32_t var_38_1[0x4] = zmm6;
        
        if (rcx_1 < arg4)
        {
        labelid_5:
            result = arg2;
        }
        else if (!(*data_1400210d4 & 4) || rcx_1 < 0x10)
        {
            void* rdx_7 = i - arg4 + 1 + rcx_1;
            
            if (i == rdx_7)
            {
            label_140014ae5:
                result = arg2;
            }
            else
            {
                while (true)
                {
                    if (*i == *arg3)
                    {
                        int64_t rcx_10 = 1;
                        
                        do
                        {
                            if ((*i)[rcx_10] != arg3[rcx_10])
                                goto label_140014b47;
                            
                            rcx_10 += 1;
                        } while (rcx_10 != arg4);
                        
                        break;
                    }
                    
                label_140014b47:
                    i = &(*i)[1];
                    
                    if (i == rdx_7)
                        goto label_140014ae5_2;
                }
                
            label_140014b42:
                result = i;
            }
        }
        else if (arg4 > 0x10)
        {
            zmm6 = *arg3;
            void* rsi_4 = i - arg4;
            void* rsi_5 = rsi_4 + rcx_1;
            bool c_1 = rsi_4 + rcx_1 < rsi_4;
            
            while (true)
            {
                int64_t rflags_3;
                int32_t temp0_4;
                temp0_4 = _mm_cmpestri(zmm6, *i, 0xc, 0x10, 0x10);
                
                if (c_1)
                {
                    if (!temp0_4)
                    {
                    label_140014ad4:
                        
                        if (!memcmp(&(*i)[0x10], &arg3[0x10], arg4 - 0x10))
                            break;
                    }
                    else
                    {
                        i = &(*i)[temp0_4];
                        
                        if (i > rsi_5)
                            goto label_140014ae5_2;
                        
                        if ((zmm6 ^ *i) == {0} ? 1 : 0)
                            goto label_140014ad4;
                    }
                    
                    i = &(*i)[1];
                }
                else
                    i = &(*i)[0x10];
                
                c_1 = i < rsi_5;
                
                if (i != rsi_5 && !c_1)
                    goto label_140014ae5_2;
            }
            
        label_140014b42_1:
            result = i;
        }
        else
        {
            bool cond:0_1 = 0x10 < arg4;
            int32_t var_58[0x4];
            memcpy(&var_58, arg3, arg4);
            zmm6 = var_58;
            
            do
            {
                int64_t rflags_1;
                int32_t temp0_1;
                temp0_1 = _mm_cmpestri(zmm6, *i, 0xc, arg4, 0x10);
                
                if (cond:0_1)
                {
                    i = &(*i)[temp0_1];
                    
                    if (temp0_1 <= 0x10 - arg4)
                        goto label_140014b42_1;
                }
                else
                    i = &(*i)[0x10];
                
                cond:0_1 = i < &(*arg2)[-0x10];
            } while (i <= &(*arg2)[-0x10]);
            
            uint32_t count = arg2 - i;
            
            if (arg2 == i)
            {
            label_140014ae5_1:
                result = arg2;
            }
            else
            {
                memcpy(&var_58, i, count);
                int64_t rflags_2;
                int32_t temp0_2;
                temp0_2 = _mm_cmpestri(zmm6, var_58, 0xc, arg4, count);
                
                if (arg2 >= i)
                {
                label_140014ae5_2:
                    result = arg2;
                }
                else
                    result = &(*i)[temp0_2];
            }
        }
    }
    else
        result = sub_140014000(arg1, arg2, *arg3);
    
    __security_check_cookie(rax_1 ^ &var_78);
    return result;
}

int64_t sub_140014b60(int128_t* arg1, void* arg2, char* arg3, void* arg4)
{
    char* rbx = arg3;
    
    if (*data_1400210d4 & 4)
        /* tailcall */
        return sub_140013e00(arg1, arg2, arg3, arg4);
    
    char var_128[0x108];
    memset(&var_128, 0, 0x100);
    void* rcx_2 = arg4 + rbx;
    
    while (rbx != rcx_2)
    {
        uint64_t rax_2 = *rbx;
        rbx = &rbx[1];
        var_128[rax_2] = 1;
    }
    
    int64_t result = 0;
    
    if (arg2)
    {
        do
        {
            if (!var_128[*(arg1 + result)])
                return result;
            
            result += 1;
        } while (result != arg2);
    }
    
    return -1;
}

uint64_t j_sub_140013980(int32_t (* arg1)[0x4], uint64_t arg2, char* arg3, void* arg4)
{
    /* tailcall */
    return sub_140013980(arg1, arg2, arg3, arg4);
}

uint64_t j_sub_140013bc0(int32_t (* arg1)[0x4], uint64_t arg2, char* arg3, void* arg4)
{
    /* tailcall */
    return sub_140013bc0(arg1, arg2, arg3, arg4);
}

uint8_t (*)[0x20] j_sub_140014000(uint8_t (* arg1)[0x20], int64_t arg2, char arg3)
{
    /* tailcall */
    return sub_140014000(arg1, arg2, arg3);
}

uint8_t (*)[0x20] j_sub_140014970(uint8_t (* arg1)[0x20], uint8_t (* arg2)[0x20], char* arg3, int64_t arg4)
{
    /* tailcall */
    return sub_140014970(arg1, arg2, arg3, arg4);
}

void std::_Xinvalid_argument(char const* _Message) __noreturn
{
    /* tailcall */
    return std::_Xinvalid_argument(_Message);
}

void std::_Xlength_error(char const* _Message) __noreturn
{
    /* tailcall */
    return std::_Xlength_error(_Message);
}

void std::_Xout_of_range(char const* _Message) __noreturn
{
    /* tailcall */
    return std::_Xout_of_range(_Message);
}

int64_t sub_140014c48(int64_t arg1)
{
    int64_t* rax = malloc(0x10);
    
    if (!rax)
    {
        std::_Xbad_alloc();
        /* no return */
    }
    
    int64_t result = data_140021948;
    *rax = result;
    rax[1] = arg1;
    data_140021948 = rax;
    return result;
}

class std::locale::_Locimp* std::locale::_Getgloballocale()
{
    /* tailcall */
    return std::locale::_Getgloballocale();
}

struct _iobuf* std::_Fiopen(char const* filename, int32_t mode, int32_t prot)
{
    /* tailcall */
    return std::_Fiopen(filename, mode, prot);
}

int64_t std::streambuf::showmanyc(class std::streambuf* this)
{
    /* tailcall */
    return std::streambuf::showmanyc(this);
}

void std::_Xbad_alloc() __noreturn
{
    /* tailcall */
    return std::_Xbad_alloc();
}

int64_t operator new(uint64_t arg1)
{
    uint64_t _Size = arg1;
    
    while (true)
    {
        int64_t result = malloc(arg1);
        
        if (result)
            return result;
        
        if (!_callnewh(_Size))
            break;
        
        arg1 = _Size;
    }
    
    if (_Size == -1)
    {
        stdext::threads::_Throw_lock_error();
        /* no return */
    }
    
    __scrt_throw_std_bad_array_new_length();
    /* no return */
}

void sub_140014cdc(void* _Block)
{
    /* tailcall */
    return sub_140015718(_Block);
}

int64_t __scrt_acquire_startup_lock()
{
    int64_t result;
    
    if (!sub_140015728())
    {
    label_140014d12:
        result = 0;
    }
    else
    {
        TEB* gsbase;
        void* StackBase = gsbase->NtTib.Self->NtTib.StackBase;
        
        do
        {
            result = 0;
            bool z_1;
            
            if (0 == data_140021960)
            {
                data_140021960 = StackBase;
                z_1 = true;
            }
            else
            {
                result = data_140021960;
                z_1 = false;
            }
            
            if (z_1)
                goto label_140014d12;
        } while (StackBase != result);
        
        result = 1;
    }
    
    return result;
}

int64_t __scrt_initialize_crt(int32_t arg1)
{
    if (!arg1)
        data_140021968 = 1;
    
    int64_t xcr0;
    sub_140015438(xcr0);
    
    if (sub_140015914() && sub_140015914())
        return 1;
    
    return 0;
}

int32_t __scrt_initialize_onexit_tables(int32_t arg1)
{
    int32_t result;
    
    if (data_140021969)
        result = 1;
    else
    {
        if (arg1 > 1)
        {
            sub_140015734(5);
            /* no return */
        }
        
        if (!sub_140015728() || arg1)
        {
            __builtin_memset(&data_140021970, 0xff, 0x30);
            data_140021969 = 1;
            result = 1;
        }
        else if (_initialize_onexit_table(&data_140021970))
            result = 0;
        else if (!_initialize_onexit_table(&data_140021988))
        {
            data_140021969 = 1;
            result = 1;
        }
        else
            result = 0;
    }
    
    return result;
}

uint64_t __scrt_is_nonwritable_in_current_image(int64_t arg1)
{
    struct Section_Header* const rdx_1 = &__section_headers;
    
    while (true)
    {
        struct Section_Header* const var_18_1 = rdx_1;
        
        if (rdx_1 == &data_1400002e8)
        {
            rdx_1 = nullptr;
            break;
        }
        
        uint64_t virtualAddress = rdx_1->virtualAddress;
        
        if (arg1 - &__dos_header >= virtualAddress
                && arg1 - &__dos_header < rdx_1->virtualSize + virtualAddress)
            break;
        
        rdx_1 = &rdx_1[1];
    }
    
    uint64_t result;
    
    if (!rdx_1)
        result = 0;
    else if (rdx_1->characteristics >= 0)
        result = 1;
    else
        result = 0;
    
    return result;
}

int64_t __scrt_release_startup_lock(char arg1)
{
    int64_t rbx;
    rbx = arg1;
    int32_t result = sub_140015728();
    
    if (result && !rbx)
    {
        data_140021960;
        data_140021960 = 0;
    }
    
    return result;
}

int64_t __scrt_uninitialize_crt(char arg1, char arg2)
{
    int64_t rbx;
    rbx = arg1;
    data_140021968;
    int64_t result;
    result = 1;
    return result;
}

_onexit_t_1 _onexit(_PVFV arg1)
{
    _onexit_t_1 _Function = arg1;
    int32_t rax;
    
    if (*data_140021970 != -1)
        rax = _register_onexit_function(&data_140021970, _Function);
    else
        rax = _crt_atexit(arg1);
    
    if (!rax)
        return _Function;
    
    return nullptr;
}

uint64_t atexit(_PVFV arg1)
{
    _onexit_t_1 rax = _onexit(arg1);
    int32_t rax_1 = -(rax);
    return -((rax_1 - rax_1)) - 1;
}

int64_t _Init_thread_footer(int32_t* arg1)
{
    AcquireSRWLockExclusive(&data_1400219a8);
    uint64_t rdx = data_1400219b0;
    int32_t rax_1 = data_140021064 + 1;
    data_140021064 = rax_1;
    *arg1 = rax_1;
    TEB* gsbase;
    *(0x18 + *(gsbase->ThreadLocalStoragePointer + (rdx << 3))) = data_140021064;
    ReleaseSRWLockExclusive(&data_1400219a8);
    /* tailcall */
    return WakeAllConditionVariable(&data_1400219a0);
}

int64_t sub_140014f90(int32_t* arg1)
{
    AcquireSRWLockExclusive(&data_1400219a8);
    
    while (true)
    {
        if (!*arg1)
        {
            *arg1 = 0xffffffff;
            break;
        }
        
        if (*arg1 != 0xffffffff)
        {
            TEB* gsbase;
            *(0x18 + *(gsbase->ThreadLocalStoragePointer + (data_1400219b0 << 3))) = data_140021064;
            break;
        }
        
        SleepConditionVariableSRW(&data_1400219a0, &data_1400219a8, 0xffffffff, 0);
    }
    
    /* tailcall */
    return ReleaseSRWLockExclusive(&data_1400219a8);
}

int64_t __GSHandlerCheck(int64_t arg1, int64_t arg2, int64_t arg3, void* arg4)
{
    sub_14001502c(arg2, arg4, *(arg4 + 0x38));
    return 1;
}

int64_t sub_14001502c(int64_t arg1, void* arg2, int32_t* arg3)
{
    int64_t r9_2;
    
    if (!(*arg3 & 4))
        r9_2 = arg1;
    else
        r9_2 = (arg3[1] + arg1) & -(arg3[2]);
    
    uint64_t rcx_2 = *(*(arg2 + 0x10) + 8);
    int64_t rax_5 = *(arg2 + 8);
    int64_t rax_8;
    
    if (!(*(rcx_2 + rax_5 + 3) & 0xf))
        rax_8 = arg1;
    else
        rax_8 = (*(rcx_2 + rax_5 + 3) & 0xfffffff0) + arg1;
    
    /* tailcall */
    return __security_check_cookie(*((*arg3 & 0xfffffff8) + r9_2) ^ rax_8);
}

int64_t __GSHandlerCheck_EH4(struct EHExceptionRecord* arg1, uint64_t arg2, struct _CONTEXT* arg3, struct _xDISPATCHER_CONTEXT* arg4)
{
    void* HandlerData = arg4->HandlerData;
    int32_t r9 = sub_14001502c(arg2, arg4, HandlerData + 4);
    
    if (!(*(HandlerData + 4) & (-((r9 - r9)) + 1)))
        return 1;
    
    return __CxxFrameHandler4(arg1, arg2, arg3, arg4);
}

void __chkstk(int64_t arg1 @ rax)
{
    void arg_8;
    void* r10 = &arg_8 - arg1;
    
    if (&arg_8 < arg1)
        r10 = nullptr;
    
    TEB* gsbase;
    void* StackLimit = gsbase->NtTib.StackLimit;
    
    if (r10 >= StackLimit)
        return;
    
    r10 &= 0xf000;
    
    do
    {
        StackLimit -= 0x1000;
        *StackLimit = 0;
    } while (r10 != StackLimit);
}

int64_t __security_check_cookie(int64_t arg1)
{
    if (arg1 == __security_cookie && !(ROLQ(arg1, 0x10) & 0xffff))
        return;
    
    /* tailcall */
    return sub_140015844();
}

struct type_info::VTable** type_info::`scalar deleting destructor'(struct type_info::VTable** arg1, char arg2)
{
    *arg1 = &type_info::`vftable';
    
    if (arg2 & 1)
        sub_140014cdc(arg1);
    
    return arg1;
}

int64_t pre_c_initialization()
{
    _set_app_type(_crt_gui_app);
    _set_fmode(0x4000);
    *__p__commode() = 0;
    
    if (__scrt_initialize_onexit_tables(1))
    {
        _RTC_Initialize();
        atexit(_RTC_Terminate);
        
        if (!_configure_narrow_argv(_crt_argv_unexpanded_arguments))
        {
            sub_140015904();
            
            if (sub_14001593c())
                __setusermatherr(sub_140015780);
            
            _configthreadlocale(0);
            
            if (sub_140015914())
                _initialize_narrow_environment();
            
            j_sub_140015780();
            return 0;
        }
    }
    
    sub_140015734(7);
    /* no return */
}

int64_t post_pgo_initialization()
{
    __scrt_initialize_default_local_stdio_options();
    return 0;
}

int64_t pre_cpp_initialization()
{
    sub_1400157d8();
    /* tailcall */
    return _set_new_mode(0);
}

uint64_t sub_1400152b0()
{
    if (!__scrt_initialize_crt(1))
    {
        sub_140015734(7);
        /* no return */
    }
    
    int64_t rdi;
    rdi = 0;
    char var_18 = 0;
    int64_t rbx;
    rbx = __scrt_acquire_startup_lock();
    int32_t rcx = data_140021958;
    
    if (rcx == 1)
    {
        sub_140015734(7);
        /* no return */
    }
    
    if (rcx)
    {
        rdi = 1;
        char var_18_1 = 1;
    }
    else
    {
        data_140021958 = 1;
        
        if (_initterm_e(&data_140017698, &data_1400176b0))
            return 0xff;
        
        _initterm(&data_140017660, &data_140017690);
        data_140021958 = 2;
    }
    
    rcx = rbx;
    __scrt_release_startup_lock(rcx);
    
    if (data_1400219e0 && __scrt_is_nonwritable_in_current_image(&data_1400219e0))
        data_1400219e0(0, 2, 0);
    
    if (data_1400219d8 && __scrt_is_nonwritable_in_current_image(&data_1400219d8))
        _register_thread_local_exe_atexit_callback(data_1400219d8);
    
    uint32_t rbx_1 = __scrt_get_show_window_mode();
    int32_t _Except = main(&__dos_header, 0, _get_narrow_winmain_command_line(), rbx_1);
    
    if (!sub_140015784())
    {
        exit(_Except);
        /* no return */
    }
    
    if (!rdi)
        _cexit();
    
    __scrt_uninitialize_crt(1, 0);
    return _Except;
}

uint64_t sub_1400153d8(int32_t arg1 @ rax, char arg2, int64_t arg3, int64_t arg4)
{
    if (!sub_140015784())
    {
        _exit(arg1);
        /* no return */
    }
    
    if (!arg2)
        _c_exit();
    
    return arg1;
}

int64_t _start()
{
    sub_14001584c();
    /* tailcall */
    return sub_1400152b0();
}

int64_t sub_140015438(int64_t arg1 @ xcr0)
{
    int32_t temp0;
    int32_t temp1;
    int32_t temp2;
    int32_t temp3;
    temp0 = __cpuid(0, 0);
    int32_t temp0_1;
    int32_t temp1_1;
    int32_t temp2_1;
    int32_t temp3_1;
    temp0_1 = __cpuid(1, 0);
    int32_t rax_2;
    uint64_t rax_3;
    
    if (!((temp3 ^ 0x49656e69) | (temp2 ^ 0x6c65746e) | (temp1 ^ 0x756e6547)))
    {
        rax_2 = temp0_1 & 0xfff3ff0;
        data_1400210d8 = 0x8000;
        data_1400210e0 = -1;
        
        if (rax_2 != 0x106c0 && rax_2 != 0x20660 && rax_2 != 0x20670)
            rax_3 = rax_2 - 0x30650;
    }
    
    int32_t r8_1;
    
    if ((temp3 ^ 0x49656e69) | (temp2 ^ 0x6c65746e) | (temp1 ^ 0x756e6547) || (rax_2 != 0x106c0
            && rax_2 != 0x20660 && rax_2 != 0x20670
            && (rax_3 > 0x20 || !TEST_BITQ(0x100010001, rax_3))))
        r8_1 = data_1400219b4;
    else
    {
        r8_1 = data_1400219b4 | 1;
        data_1400219b4 = r8_1;
    }
    
    int32_t r9 = 0;
    int32_t r11 = 0;
    int32_t rsi;
    int32_t r10;
    
    if (temp0 < 7)
    {
        r10 = 0;
        rsi = 0;
    }
    else
    {
        int32_t temp0_2;
        int32_t temp1_2;
        int32_t temp2_2;
        int32_t temp3_2;
        temp0_2 = __cpuid(7, 0);
        rsi = temp3_2;
        r10 = temp1_2;
        
        if (TEST_BITD(temp1_2, 9))
            data_1400219b4 = r8_1 | 2;
        
        if (temp0_2 >= 1)
        {
            int32_t temp0_3;
            int32_t temp1_3;
            int32_t temp2_3;
            int32_t temp3_3;
            temp0_3 = __cpuid(7, 1);
            r9 = temp3_3;
        }
        
        if (temp0 >= 0x24)
        {
            int32_t temp0_4;
            int32_t temp1_4;
            int32_t temp2_4;
            int32_t temp3_4;
            temp0_4 = __cpuid(0x24, 0);
            r11 = temp1_4;
        }
    }
    
    int64_t rax_8 = data_1400210e8 & 0xfffffffffffffffe;
    data_1400210d0 = 1;
    data_1400210d4 = 2;
    data_1400210e8 = rax_8;
    
    if (TEST_BITD(temp2_1, 0x14))
    {
        data_1400210d0 = 2;
        data_1400210e8 = rax_8 & 0xffffffffffffffef;
        data_1400210d4 = 6;
    }
    
    if (TEST_BITD(temp2_1, 0x1b))
    {
        int32_t temp0_5;
        int32_t temp1_5;
        temp0_5 = _xgetbv(0, arg1);
        uint64_t rdx_10 = temp0_5 << 0x20 | temp1_5;
        
        if (TEST_BITD(temp2_1, 0x1c) && (rdx_10 & 6) == 6)
        {
            int32_t rax_13 = data_1400210d4 | 8;
            data_1400210d0 = 3;
            data_1400210d4 = rax_13;
            int64_t rax_16;
            
            if (!(r10 & 0x20))
                rax_16 = data_1400210e8;
            else
            {
                data_1400210d0 = 5;
                data_1400210d4 = rax_13 | 0x20;
                rax_16 = data_1400210e8 & 0xfffffffffffffffd;
                data_1400210e8 = rax_16;
                
                if ((r10 & 0xd0030000) == 0xd0030000)
                {
                    if ((rdx_10 & 0xe0) != 0xe0)
                        rax_16 = data_1400210e8;
                    else
                    {
                        int64_t rax_18 = data_1400210e8;
                        data_1400210d4 |= 0x40;
                        rax_16 = rax_18 & 0xffffffffffffffdb;
                        data_1400210d0 = 6;
                        data_1400210e8 = rax_16;
                    }
                }
            }
            
            if (TEST_BITD(rsi, 0x17))
                data_1400210e8 = rax_16 & 0xfffffffffeffffff;
            
            if (TEST_BITD(r9, 0x13) && (rdx_10 & 0xe0) == 0xe0)
            {
                int64_t rdx_11 = data_1400210e8;
                int32_t rcx_7 = r11 & 0x400ff;
                data_1400219b8 = rcx_7;
                int64_t rdx_12 = rdx_11 & ~((r11 >> 0x10 & 6) | 0x1000029);
                data_1400210e8 = rdx_12;
                
                if (rcx_7 > 1)
                    data_1400210e8 = rdx_12 & 0xffffffffffffffbf;
            }
        }
        
        if (TEST_BITD(r9, 0x15) && TEST_BITQ(rdx_10, 0x13))
            data_1400210e8 &= 0xffffffffffffff7f;
    }
    
    return 0;
}

struct std::exception::std::bad_alloc::VTable** sub_1400156d4(struct std::exception::std::bad_alloc::VTable** arg1)
{
    arg1[2] = 0;
    arg1[1] = "bad allocation";
    *arg1 = &std::bad_alloc::`vftable'{for `std::exception'};
    return arg1;
}

void __scrt_throw_std_bad_array_new_length() __noreturn
{
    struct std::exception::std::bad_alloc::VTable* exceptionObject;
    sub_1400156d4(&exceptionObject);
    _CxxThrowException(&exceptionObject, &data_14001efb8);
    /* no return */
}

void sub_140015718(void* _Block)
{
    /* tailcall */
    return free(_Block);
}

int64_t sub_140015720() __pure
{
    return 1;
}

int64_t sub_140015728()
{
    int64_t result;
    result = data_140021100;
    return result;
}

void sub_140015734(int32_t arg1) __noreturn
{
    trap(0xd);
}

int64_t __scrt_get_show_window_mode()
{
    STARTUPINFOW startupInfo;
    memset(&startupInfo, 0, 0x68);
    GetStartupInfoW(&startupInfo);
    int64_t result = 0xa;
    
    if (startupInfo.dwFlags & 1)
        result = startupInfo.wShowWindow;
    
    return result;
}

int64_t j_sub_140015780()
{
    /* tailcall */
    return sub_140015780();
}

int64_t sub_140015780() __pure
{
    return 0;
}

HMODULE sub_140015784()
{
    HMODULE result = GetModuleHandleW(nullptr);
    int64_t rcx_1;
    
    if (result && result->unused == 0x5a4d)
        rcx_1 = *(result + 0x3c);
    
    if (!result || result->unused != 0x5a4d || *(rcx_1 + result) != 0x4550
            || *(rcx_1 + result + 0x18) != 0x20b || *(rcx_1 + result + 0x84) <= 0xe)
        result = 0;
    else
        result = *(rcx_1 + result + 0xf8);
    
    return result;
}

int64_t sub_1400157d8()
{
    /* tailcall */
    return SetUnhandledExceptionFilter(__scrt_unhandled_exception_filter);
}

int64_t __scrt_unhandled_exception_filter(int64_t* arg1)
{
    int32_t* rbx = *arg1;
    
    if (*rbx == 0xe06d7363 && rbx[6] == 4)
    {
        int32_t rdx_1 = rbx[8];
        
        if (rdx_1 - 0x19930520 <= 2 || rdx_1 == 0x1994000)
        {
            *__current_exception() = rbx;
            *__current_exception_context() = arg1[1];
            terminate();
            /* no return */
        }
    }
    
    return 0;
}

void sub_140015844() __noreturn
{
    trap(0xd);
}

uint64_t sub_14001584c()
{
    uint64_t __security_cookie_1 = __security_cookie;
    
    if (__security_cookie_1 == 0x2b992ddfa232)
    {
        FILETIME systemTimeAsFileTime;
        __builtin_memset(&systemTimeAsFileTime, 0, 8);
        GetSystemTimeAsFileTime(&systemTimeAsFileTime);
        int64_t rax;
        rax = systemTimeAsFileTime.dwLowDateTime;
        *(&rax + 4) = systemTimeAsFileTime.dwHighDateTime;
        int64_t var_18 = rax;
        uint64_t rax_2 = GetCurrentThreadId();
        var_18 ^= rax_2;
        uint64_t rax_4 = GetCurrentProcessId();
        var_18 ^= rax_4;
        int64_t performanceCount;
        QueryPerformanceCounter(&performanceCount);
        __security_cookie_1 =
            (performanceCount << 0x20 ^ performanceCount ^ var_18 ^ &var_18) & 0xffffffffffff;
        
        if (__security_cookie_1 == 0x2b992ddfa232)
            __security_cookie_1 = 0x2b992ddfa233;
        
        __security_cookie = __security_cookie_1;
    }
    
    uint64_t result = ~__security_cookie_1;
    data_1400210c0 = result;
    return result;
}

int64_t sub_1400158fc() __pure
{
    return 0x4000;
}

int64_t sub_140015904()
{
    /* tailcall */
    return InitializeSListHead(&data_1400219c0);
}

int64_t sub_140015914() __pure
{
    int64_t result;
    result = 1;
    return result;
}

int64_t sub_140015918() __pure
{
    return &data_1400219d0;
}

int64_t __scrt_initialize_default_local_stdio_options()
{
    data_140021910 |= 0x24;
    data_1400219d0 |= 2;
    return &data_1400219d0;
}

int64_t sub_14001593c()
{
    int64_t result;
    result = !data_1400210f0;
    return result;
}

int64_t sub_140015948() __pure
{
    return &data_1400219e0;
}

int64_t sub_140015950() __pure
{
    return &data_1400219d8;
}

void _RTC_Initialize()
{
    for (int64_t* i = &data_14001d770; i < &data_14001d770; i = &i[1])
    {
        int64_t rax = *i;
        
        if (rax)
            rax();
    }
}

void _RTC_Terminate()
{
    for (int64_t* i = &data_14001d780; i < &data_14001d780; i = &i[1])
    {
        int64_t rax = *i;
        
        if (rax)
            rax();
    }
}

BOOL K32EnumProcessModules(HANDLE hProcess, HMODULE* lphModule, uint32_t cb, uint32_t* lpcbNeeded)
{
    /* tailcall */
    return K32EnumProcessModules(hProcess, lphModule, cb, lpcbNeeded);
}

HANDLE CreateToolhelp32Snapshot(enum CREATE_TOOLHELP_SNAPSHOT_FLAGS dwFlags, uint32_t th32ProcessID)
{
    /* tailcall */
    return CreateToolhelp32Snapshot(dwFlags, th32ProcessID);
}

BOOL Process32First(HANDLE hSnapshot, struct PROCESSENTRY32* lppe)
{
    /* tailcall */
    return Process32First(hSnapshot, lppe);
}

BOOL Process32Next(HANDLE hSnapshot, struct PROCESSENTRY32* lppe)
{
    /* tailcall */
    return Process32Next(hSnapshot, lppe);
}

void _purecall() __noreturn
{
    /* tailcall */
    return _purecall();
}

void __std_terminate() __noreturn
{
    /* tailcall */
    return __std_terminate();
}

char* strrchr(char const* string, int32_t ch)
{
    /* tailcall */
    return strrchr(string, ch);
}

char* strstr(char const* str1, char const* str2)
{
    /* tailcall */
    return strstr(str1, str2);
}

void __std_exception_copy(struct __std_exception_data* from, struct __std_exception_data* to)
{
    /* tailcall */
    return __std_exception_copy(from, to);
}

void __std_exception_destroy(struct __std_exception_data* data)
{
    /* tailcall */
    return __std_exception_destroy(data);
}

void _CxxThrowException(void* pExceptionObject, struct _s__ThrowInfo* pThrowInfo) __noreturn
{
    /* tailcall */
    return _CxxThrowException(pExceptionObject, pThrowInfo);
}

enum _EXCEPTION_DISPOSITION __CxxFrameHandler4(struct EHExceptionRecord* pExcept, uint64_t RN, struct _CONTEXT* pContext, struct _xDISPATCHER_CONTEXT* pDC)
{
    /* tailcall */
    return __CxxFrameHandler4(pExcept, RN, pContext, pDC);
}

int32_t memcmp(void const* buffer1, void const* buffer2, uint64_t count)
{
    /* tailcall */
    return memcmp(buffer1, buffer2, count);
}

int64_t memcpy(void* dest, void const* src, uint32_t count)
{
    /* tailcall */
    return memcpy(dest, src, count);
}

int64_t memmove(void* dest, void const* src, uint32_t count)
{
    /* tailcall */
    return memmove(dest, src, count);
}

int64_t memset(void* dest, int32_t c, uint64_t count)
{
    /* tailcall */
    return memset(dest, c, count);
}

enum _EXCEPTION_DISPOSITION __C_specific_handler(struct _EXCEPTION_RECORD* ExceptionRecord, void* EstablisherFrame, struct _CONTEXT* ContextRecord, struct _DISPATCHER_CONTEXT* DispatcherContext)
{
    /* tailcall */
    return __C_specific_handler(ExceptionRecord, EstablisherFrame, ContextRecord, 
        DispatcherContext);
}

int64_t __current_exception()
{
    /* tailcall */
    return __current_exception();
}

int64_t __current_exception_context()
{
    /* tailcall */
    return __current_exception_context();
}

void free(void* _Block)
{
    /* tailcall */
    return free(_Block);
}

int64_t malloc(uint64_t _Size)
{
    /* tailcall */
    return malloc(_Size);
}

float ceilf(float _X)
{
    /* tailcall */
    return ceilf(_X);
}

int32_t strcmp(char const* _Str1, char const* _Str2)
{
    /* tailcall */
    return strcmp(_Str1, _Str2);
}

char* strcpy(char* _Destination, char const* _Source)
{
    /* tailcall */
    return strcpy(_Destination, _Source);
}

uint64_t strlen(char const* _Str)
{
    /* tailcall */
    return strlen(_Str);
}

char* strncpy(char* _Destination, char const* _Source, uint64_t _Count)
{
    /* tailcall */
    return strncpy(_Destination, _Source, _Count);
}

int32_t _callnewh(uint64_t _Size)
{
    /* tailcall */
    return _callnewh(_Size);
}

errno_t _configure_narrow_argv(enum _crt_argv_mode mode)
{
    /* tailcall */
    return _configure_narrow_argv(mode);
}

int32_t _initialize_narrow_environment()
{
    /* tailcall */
    return _initialize_narrow_environment();
}

int32_t _initialize_onexit_table(struct _onexit_table_t* _Table)
{
    /* tailcall */
    return _initialize_onexit_table(_Table);
}

int32_t _register_onexit_function(struct _onexit_table_t* _Table, _onexit_t_1 _Function)
{
    /* tailcall */
    return _register_onexit_function(_Table, _Function);
}

int32_t _crt_atexit(_PVFV _Function)
{
    /* tailcall */
    return _crt_atexit(_Function);
}

void _cexit()
{
    /* tailcall */
    return _cexit();
}

int32_t _seh_filter_exe(uint32_t _ExceptionNum, struct _EXCEPTION_POINTERS* _ExceptionPtr)
{
    /* tailcall */
    return _seh_filter_exe(_ExceptionNum, _ExceptionPtr);
}

void _set_app_type(enum _crt_app_type _Type)
{
    /* tailcall */
    return _set_app_type(_Type);
}

void __setusermatherr(_UserMathErrorFunctionPointer _UserMathErrorFunction)
{
    /* tailcall */
    return __setusermatherr(_UserMathErrorFunction);
}

char* _get_narrow_winmain_command_line()
{
    /* tailcall */
    return _get_narrow_winmain_command_line();
}

void _initterm(_PVFV* _First, _PVFV* _Last)
{
    /* tailcall */
    return _initterm(_First, _Last);
}

int32_t _initterm_e(_PIFV* _First, _PIFV* _Last)
{
    /* tailcall */
    return _initterm_e(_First, _Last);
}

void exit(int32_t _Except) __noreturn
{
    /* tailcall */
    return exit(_Except);
}

void _exit(int32_t _Except) __noreturn
{
    /* tailcall */
    return _exit(_Except);
}

errno_t _set_fmode(int32_t _Value)
{
    /* tailcall */
    return _set_fmode(_Value);
}

void _c_exit()
{
    /* tailcall */
    return _c_exit();
}

void _register_thread_local_exe_atexit_callback(_tls_callback_type _Callback)
{
    /* tailcall */
    return _register_thread_local_exe_atexit_callback(_Callback);
}

int32_t _configthreadlocale(int32_t _Flag)
{
    /* tailcall */
    return _configthreadlocale(_Flag);
}

int32_t _set_new_mode(int32_t _NewMode)
{
    /* tailcall */
    return _set_new_mode(_NewMode);
}

int32_t* __p__commode()
{
    /* tailcall */
    return __p__commode();
}

void terminate() __noreturn
{
    /* tailcall */
    return terminate();
}

void _guard_dispatch_icall_nop(void (* arg1)())
{
    int64_t entry_rax;
    /* jump -> entry_rax */
}

int64_t sub_140015b20()
{
    int64_t rax;
    /* tailcall */
    return rax();
}

int64_t Concurrency::details::WorkQueue::Steal::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006490(arg2 + 0x30);
}

int64_t std::basic_ios<char,struct std::char_traits<char> >::init::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006490(arg2 + 0x40);
}

int64_t std::num_put<wchar_t,class std::ostreambuf_iterator<wchar_t,struct std::char_traits<wchar_t> > >::_Fput::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006450(arg2 + 0x30);
}

int64_t Concurrency::task_completion_event<struct std::pair<uint8_t,class Concurrency::details::_CancellationTokenState* __ptr64> >::set::dtor$1::dtor$1(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_1400066b0(arg2 + 0xa0);
}

int64_t std::money_get<uint16_t,class std::istreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Getmfld::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_1400066e0(arg2 + 0xa8);
}

int64_t Concurrency::details::_Originator::_send<enum Concurrency::agent_status>::dtor$2::dtor$2(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006530(arg2 + 0x20);
}

int64_t Concurrency::details::_Originator::_send<uint64_t>::dtor$2::dtor$2(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_1400064a0(arg2 + 0x20);
}

int64_t <lambda_508dc996854572947a45292d62928d80>::operator()::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006770(arg2 + 0x28);
}

int64_t Concurrency::propagator_block<class Concurrency::multi_link_registry<class Concurrency::ITarget<uint64_t> >,class Concurrency::multi_link_registry<class Concurrency::ISource<uint64_t> >,class Concurrency::ordered_message_processor<uint64_t> >::link_source::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_1400066f0(arg2 + 0x28);
}

int64_t sub_140015bc0(int64_t arg1, void* arg2)
{
    void* arg_10 = arg2;
    int64_t* rdx = *(arg2 + 0x70);
    std::ios::setstate(*(*rdx + 4) + rdx, 4, 1);
    return 0;
}

int64_t sub_140015c00(int64_t arg1, void* arg2)
{
    /* tailcall */
    return std::_Lockit::~_Lockit(arg2 + 0x48);
}

int64_t std::num_put<char,class std::ostreambuf_iterator<char,struct std::char_traits<char> > >::_Fput::dtor$2::dtor$2(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006690(arg2 + 0x40);
}

int64_t sub_140015c20(int64_t arg1, void* arg2)
{
    int32_t result = *(arg2 + 0x40) & 1;
    
    if (!result)
        return result;
    
    *(arg2 + 0x40) &= 0xfffffffe;
    return std::ios::~ios<char, struct std::char_traits<char> >(*(arg2 + 0xb0) + 0xb0);
}

int64_t sub_140015c60(int64_t arg1, void* arg2)
{
    *(arg2 + 0xb0);
    /* tailcall */
    return std::istream::~istream<char, struct std::char_traits<char> >();
}

int64_t sub_140015c80(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006580(*(arg2 + 0xb0) + 0x10);
}

int64_t std::num_put<uint16_t,class std::ostreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Fput::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006740(arg2 + 0x58);
}

int64_t sub_140015ca0()
{
    /* tailcall */
    return sub_140006610(&data_1400218d8);
}

int64_t sub_140015cb0()
{
    /* tailcall */
    return sub_1400064c0(&data_1400218e8);
}

int64_t sub_140015cc0()
{
    /* tailcall */
    return _guard_check_icall(&data_140021000);
}

int64_t sub_140015cd0()
{
    /* tailcall */
    return sub_140006450(&data_140021020);
}

int64_t sub_140015ce0(int64_t arg1, void* arg2)
{
    return sub_140014cdc(*(arg2 + 0x30));
}

int64_t Concurrency::agent::cancel::dtor$1::dtor$1(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x30);
}

int64_t std::locale::_Locimp::_Locimp_dtor::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x40);
}

int64_t sub_140015d20(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006350(arg2 + 0x290);
}

int64_t sub_140015d30(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x210);
}

int64_t sub_140015d40(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x250);
}

int64_t sub_140015d50(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x1f0);
}

int64_t sub_140015d60(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x230);
}

int64_t std::money_put<uint16_t,class std::ostreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Putmfld::dtor$7::dtor$7(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x1d0);
}

int64_t Concurrency::agent::wait_for_all::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x270);
}

int64_t sub_140015d90(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x290);
}

int64_t sub_140015da0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006450(arg2 + 0x2b0);
}

int64_t sub_140015db0(int64_t arg1, void* arg2)
{
    return sub_140014cdc(*(arg2 + 0x58));
}

int64_t std::money_get<char,class std::istreambuf_iterator<char,struct std::char_traits<char> > >::_Getmfld::dtor$14::dtor$14(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0xe0);
}

int64_t sub_140015de0(int64_t arg1, void* arg2)
{
    int32_t result = *(arg2 + 0x28) & 1;
    
    if (!result)
        return result;
    
    *(arg2 + 0x28) &= 0xfffffffe;
    return j_sub_1400105c0(arg2 + 0xe0);
}

int64_t sub_140015e10(int64_t arg1, void* arg2)
{
    int32_t result = *(arg2 + 0x28) & 2;
    
    if (!result)
        return result;
    
    *(arg2 + 0x28) &= 0xfffffffd;
    return j_sub_1400105c0(arg2 + 0x100);
}

int64_t std::money_get<char,class std::istreambuf_iterator<char,struct std::char_traits<char> > >::_Getmfld::dtor$2::dtor$2(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x130);
}

int64_t std::time_put<uint16_t,class std::ostreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::do_put::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x60);
}

int64_t std::basic_ios<uint16_t,struct std::char_traits<uint16_t> >::init::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x40);
}

int64_t Concurrency::task_completion_event<uint8_t>::set::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x20);
}

int64_t std::money_get<uint16_t,class std::istreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Getmfld::dtor$4::dtor$4(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x78);
}

int64_t Concurrency::task_completion_event<class std::shared_ptr<struct Concurrency::details::_ExceptionHolder>,uint8_t>::_StoreException<class std::shared_ptr<struct Concurrency::details::_ExceptionHolder> >::dtor$1::dtor$1(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x38);
}

int64_t std::num_get<uint16_t,class std::istreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Getffld::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x58);
}

int64_t std::num_get<wchar_t,class std::istreambuf_iterator<wchar_t,struct std::char_traits<wchar_t> > >::_Getffldx::dtor$1::dtor$1(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x98);
}

int64_t __ExceptionPtr::_CopyException::dtor$5::dtor$5(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0xc0);
}

int64_t sub_140015ed0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006350(arg2 + 0x120);
}

int64_t sub_140015ee0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x100);
}

int64_t std::money_put<uint16_t,class std::ostreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Putmfld::dtor$1::dtor$1(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x80);
}

int64_t sub_140015f00(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x120);
}

int64_t sub_140015f10(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006450(arg2 + 0x140);
}

int64_t sub_140015f20(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_1400067a0(arg2 + 0x350);
}

int64_t sub_140015f30(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006350(arg2 + 0x2d0);
}

int64_t sub_140015f40(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x220);
}

int64_t sub_140015f50(int64_t arg1, void* arg2)
{
    int32_t result = *(arg2 + 0x38) & 1;
    
    if (!result)
        return result;
    
    *(arg2 + 0x38) &= 0xfffffffe;
    return j_sub_1400105c0(arg2 + 0x2b0);
}

int64_t sub_140015f80(int64_t arg1, void* arg2)
{
    int32_t result = *(arg2 + 0x38) & 4;
    
    if (!result)
        return result;
    
    *(arg2 + 0x38) &= 0xfffffffb;
    return j_sub_1400105c0(arg2 + 0x330);
}

int64_t sub_140015fb0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x290);
}

int64_t sub_140015fc0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x240);
}

int64_t sub_140015fd0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x210);
}

int64_t sub_140015fe0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x260);
}

int64_t sub_140015ff0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return _guard_check_icall(arg2 + 0x2d0);
}

int64_t sub_140016000(int64_t arg1, void* arg2)
{
    /* tailcall */
    return sub_140006450(arg2 + 0x2f0);
}

int64_t sub_140016010(int64_t arg1, void* arg2)
{
    return sub_140014cdc(*(arg2 + 0x40));
}

int64_t std::money_get<uint16_t,class std::istreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Getmfld::dtor$2::dtor$2(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0xd0);
}

int64_t std::money_get<uint16_t,class std::istreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Getmfld::dtor$15::dtor$15(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0xb0);
}

int64_t std::money_put<char,class std::ostreambuf_iterator<char,struct std::char_traits<char> > >::_Putmfld::dtor$7::dtor$7(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_140010630(arg2 + 0x140);
}

int64_t std::money_get<wchar_t,class std::istreambuf_iterator<wchar_t,struct std::char_traits<wchar_t> > >::_Getmfld::dtor$3::dtor$3(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_140010630(arg2 + 0x160);
}

int64_t sub_140016070(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_140010630(arg2 + 0x120);
}

int64_t Concurrency::details::SchedulerBase::ResetDefaultSchedulerPolicy::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_140010630(arg2 + 0x50);
}

int64_t std::num_get<char,class std::istreambuf_iterator<char,struct std::char_traits<char> > >::do_get::dtor$4::dtor$4(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x70);
}

int64_t std::num_put<char,class std::ostreambuf_iterator<char,struct std::char_traits<char> > >::_Fput::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_140010630(arg2 + 0x40);
}

int64_t std::money_put<uint16_t,class std::ostreambuf_iterator<uint16_t,struct std::char_traits<uint16_t> > >::_Putmfld::dtor$4::dtor$4(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0xa0);
}

int64_t Concurrency::details::_ScheduleFuncWithAutoInline::dtor$0::dtor$0(int64_t arg1, void* arg2)
{
    /* tailcall */
    return j_sub_1400105c0(arg2 + 0x50);
}

int64_t Concurrency::details::_UnrealizedChore::_UnstructuredChoreWrapper::catch$2::catch$2() __pure
{
    int64_t rdx;
    int64_t arg_10 = rdx;
    return 0;
}

uint64_t __scrt_is_nonwritable_in_current_image$filt$0(int64_t* arg1)
{
    int32_t rcx;
    rcx = **arg1 == 0xc0000005;
    return rcx;
}

int64_t sub_140016106(int64_t* arg1)
{
    return _seh_filter_exe(**arg1, arg1);
}

int64_t Concurrency::details::xb23c4834::_Task_cv::operator[]::_Task_cv::()
{
    sub_1400064c0(&data_1400218e8);
    /* tailcall */
    return sub_140006610(&data_1400218d8);
}

int64_t sub_140016150()
{
    /* tailcall */
    return sub_140006350(&data_140021000);
}

void sub_140016160()
{
    void* rcx = data_1400218b0;
    
    if (!rcx)
        return;
    
    void* rax_4;
    
    if ((data_1400218c0 - rcx) >> 3 << 3 < 0x1000)
        rax_4 = rcx;
    else
    {
        rax_4 = *(rcx - 8);
        
        if (rcx - rax_4 - 8 > 0x1f)
            trap(0xd);
    }
    
    sub_140014cdc(rax_4);
    __builtin_memset(&data_1400218b0, 0, 0x18);
}

void sub_1400161d4()
{
    while (true)
    {
        int64_t* rbx_1 = data_140021948;
        
        if (!rbx_1)
            break;
        
        int64_t* rcx_1 = rbx_1[1];
        data_140021948 = *rbx_1;
        int64_t* rax_4 = (*(*rcx_1 + 0x10))();
        
        if (rax_4)
            (**rax_4)(rax_4, 1);
        
        free(rbx_1);
    }
}

