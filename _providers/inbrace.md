---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://inbrace.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.insmilebraces.com/ — a different registrable domain (inbrace.com -> insmilebraces.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/inbrace/security/inbrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inbrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inbrace.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/inbrace_stock/
coverage:
  checked: '2026-08-23'
  detail: Swift Health Systems, Inc. (InBrace) ceased operations in April 2025 and every path on inbrace.com — apex, /.well-known/*, /openapi.json, /llms.txt, /docs, /api — now answers HTTP 301 into insmilebraces.com, the site of InSmile Braces, the separate company that bought the IP; the surviving portal host is a login-gated React app whose only backend is an internal /api/ path, so there is no InBrace-owned contract left to read.
  evidence:
  - status: 301
    url: https://inbrace.com/
  - status: 301
    url: https://inbrace.com/openapi.json
  - status: 301
    url: https://inbrace.com/.well-known/agent-card.json
  - status: 404
    url: https://www.insmilebraces.com/openapi.json
  - status: 404
    url: https://www.insmilebraces.com/llms.txt
  - status: 401
    url: https://portal.insmilebraces.com/openapi.json
  reason: defunct
  state: none
created: '2026-08-23'
description: InBrace was the lingual orthodontics brand of Swift Health Systems, Inc., an Irvine, California medical-device company co-founded in 2012 by orthodontists John Pham and Hongsheng Tong. Its patented INBRACE Smartwires were programmed from digital scans of a patient's teeth and bonded behind the teeth, moving teeth continuously without relying on patient compliance; the product reached market in 2016 and was sold to orthodontic practices through a doctor-facing case-submission portal at portal.inbrace.com rather than through any public developer program. The company raised roughly $70 million in total, including a $45 million Series C led by Vivo Capital with Novo Holdings and venBio Partners in 2019. InBrace ceased operations in April 2025, citing tightening capital markets and slower-than-expected adoption, leaving providers with cases mid-treatment. Its intellectual property, production equipment and manufacturing assets were acquired by orthodontist Dr. Scott Schwartz, who
  relaunched the technology in August 2025 as InSmile Braces — an independent company operated by Lorelli Technologies and explicitly separate from InBrace. As of this profile inbrace.com and portal.inbrace.com 301-redirect wholesale to insmilebraces.com, so no InBrace-origin content is served from any host. InBrace never published an API, SDK, developer portal or machine-readable specification, and none is served today.
layout: provider
modified: '2026-08-23'
name: InBrace
nav: Providers
network: true
overview: InBrace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Orthodontics, Dental, Medical Devices, and Health.
random_paper: 4
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inbrace/inbrace-2026-09-02T145846.png
security:
- kind: domain-security
  name: InBrace Domain Security
  slug: inbrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inbrace
tags:
- Company
- Orthodontics
- Dental
- Medical Devices
- Health
- Lingual Braces
- Consumer Health
- Defunct
website: https://inbrace.com/
---
