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
api_count: 1
apis:
- description: Documentation for Deccanvault product, covering client workspace, admin console, and reference help.
  name: Deccanvault Documentation
  slug: deccanvault-documentation
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/deccan-ai/hosts/deccan-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deccan-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/deccan-ai/vendors/deccan-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deccan-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deccan-ai/security/deccan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deccan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deccan.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.deccan.ai/blogs
- group: company
  title: ''
  type: AboutUs
  url: https://www.deccan.ai/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.deccan.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deccan.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deccan.ai/legal/privacy-policy
coverage:
  checked: '2026-11-30'
  detail: Documentation is served as HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://data.deccan.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Deccan AI provides high‑quality post‑training datasets and evaluation environments for AI models across coding, multimodal, and physical domains. Their platform offers curated RL environments, dataset access, and enterprise‑grade tools to accelerate model performance, ensure safety, and enable robust evaluation for researchers and enterprises alike.
image: https://cdn.prod.website-files.com/66d017bee914d25aa0a45529/69c430c36856d1bb423b9d8b_69b5308bc203f76642d5a1ca_image-p-2000.webp
layout: provider
modified: '2026-11-30'
name: Deccan AI
nav: Providers
network: true
overview: 'Deccan AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Datasets, Evaluation, and RL.


  Deccan AI''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deccan AI Domain Security
  slug: deccan-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deccan-ai
tags:
- Company
- Artificial Intelligence
- Datasets
- Evaluation
- RL
- Multi-Modal
website: https://www.deccan.ai/
---
