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
- description: API reference for Nucleai AI platform providing tissue intelligence services. Documentation is hosted at https://nucleai.ai/platform/ but no machine‑readable contract was found.
  name: Nucleai Platform API
  slug: nucleai-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nucleai-ai/llms/nucleai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nucleai-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nucleai-ai/hosts/nucleai-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nucleai-ai-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nucleai.ai/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/nucleai-ai/security/nucleai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nucleai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nucleai.ai/
- group: company
  title: ''
  type: Blog
  url: https://nucleai.ai/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://nucleai.ai/platform/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nucleai.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nucleai.ai/user-terms/
coverage:
  checked: '2026-12-17'
  detail: API docs at https://nucleai.ai/platform/ are a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI/AsyncAPI spec discovered.
  evidence:
  - status: 200
    url: https://app.nucleai.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Nucleai AI provides AI-driven tissue intelligence solutions for biopharma, enabling drug developers to understand why therapies work and identify patient populations that will benefit. Their platform integrates multimodal imaging, spatial transcriptomics, and clinical outcomes data, delivering actionable insights through expert-led analysis and certified medical device software.
image: https://nucleai.ai/wp-content/uploads/2026/08/hero-img-1024x677.png
layout: provider
modified: '2026-12-17'
name: Nucleai AI
nav: Providers
network: true
overview: 'Nucleai AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biopharma, Tissue Intelligence, and Drug Development.


  Nucleai AI''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nucleai AI Domain Security
  slug: nucleai-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nucleai-ai
tags:
- Company
- Artificial Intelligence
- Biopharma
- Tissue Intelligence
- Drug Development
website: https://nucleai.ai/
---
