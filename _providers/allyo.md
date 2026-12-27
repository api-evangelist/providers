---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.allyo.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.hirevue.com/platform/candidate-engagement-tools — a different registrable domain (allyo.com -> hirevue.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/allyo/security/allyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allyo.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allyo
- group: company
  title: ''
  type: Twitter
  url: https://x.com/allyoai
coverage:
  checked: '2026-08-10'
  detail: AllyO was acquired by HireVue in October 2020 and no longer exists as an independent company — www.allyo.com 301-redirects to hirevue.com/platform/conversational-ai-and-automation, the apex allyo.com returns 502, api.allyo.com resolves only to an internal VPN load balancer that never completes a TLS handshake, and the one surviving host, services.allyo.com, is the login-gated "HireVue Assistant Dashboard" customer app with no public developer surface.
  evidence:
  - status: 301
    url: https://www.allyo.com/
  - status: 502
    url: https://allyo.com/
  - status: 0
    url: https://api.allyo.com/
  - status: 200
    url: https://services.allyo.com/dashboard/list/
  - status: 404
    url: https://services.allyo.com/openapi.json
  - status: 403
    url: https://services.allyo.com/graphql
  - status: 404
    url: https://www.allyo.com/.well-known/agent-card.json
  - status: 404
    url: https://www.allyo.com/llms.txt
  - status: 0
    url: https://status.allyo.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: AllyO is an HR-tech company, founded in 2016 in Palo Alto, California, that built a conversation-first, AI recruiting chatbot and automation platform for high-volume hiring. Its chatbot let candidates apply to jobs, answer common questions, get screened, and schedule interviews via text and web chat 24/7, with integrations into applicant tracking systems, job boards, and background-check providers. AllyO raised roughly $64M in venture funding (including a $45M round in 2019 backed by investors such as Sapphire Ventures) before being acquired by HireVue in October 2020. The AllyO product now lives inside HireVue as its Conversational AI and Automation offering; www.allyo.com 301-redirects to HireVue and AllyO no longer operates an independent public developer or API surface. This profile is retained as an acquired-company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allyo.png
layout: provider
modified: '2026-08-10'
name: AllyO
nav: Providers
network: true
overview: AllyO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Conversational AI, and Chatbots.
random_paper: 25
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 18.8
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.17
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allyo/allyo-2026-07-25T195728.png
security:
- kind: domain-security
  name: AllyO Domain Security
  slug: allyo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: allyo
tags:
- Company
- Human Resources
- Recruiting
- Conversational AI
- Chatbots
- Hiring Automation
- Applicant Tracking
- Acquired
website: https://www.allyo.com/
---
