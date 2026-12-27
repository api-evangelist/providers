---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
- group: agent
  href: https://artifacts.apis.io/soren/llms/soren-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soren-llms.txt
- group: other
  href: https://artifacts.apis.io/soren/hosts/soren-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soren-hosts.yml
- group: other
  href: https://artifacts.apis.io/soren/vendors/soren-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soren-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soren/security/soren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soren-ai.com
- group: company
  title: ''
  type: Blog
  url: https://soren-ai.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://soren-ai.com/blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soren-ai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soren-ai.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soren-ai-inc/
- group: other
  title: ''
  type: X
  url: https://x.com/soren_ai_inc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://soren-ai.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://soren-ai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Soren AI is a forward-deployed AI engineering services firm; its site (sitemap, llms.txt, how-we-work) names no API, docs or developer program, /docs and /developers return 404, and api.soren-ai.com does not answer.
  evidence:
  - status: 200
    url: https://soren-ai.com/llms.txt
  - status: 404
    url: https://soren-ai.com/docs
  - status: 404
    url: https://soren-ai.com/developers
  - status: 200
    url: https://soren-ai.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Soren AI is an AI‑native engineering firm that embeds engineers and researchers directly into established businesses to build production‑ready AI systems. It works with companies across legal, finance, technology, healthcare, government, e‑commerce, logistics and nonprofit sectors, delivering AI‑powered solutions in weeks.
image: https://soren-ai.com/og
layout: provider
modified: '2026-12-23'
name: Soren AI
nav: Providers
network: true
overview: 'Soren AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Transformation, AI Engineering, Enterprise AI, Legal, and Finance.


  Soren AI''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soren AI Domain Security
  slug: soren-domain-security
  summary_line: TLSv1.3 · HSTS
slug: soren
tags:
- AI Transformation
- AI Engineering
- Enterprise AI
- Legal
- Finance
- Healthcare
- E-Commerce
- Non-Profit
website: https://soren-ai.com
---
