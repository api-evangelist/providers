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
- group: other
  href: https://artifacts.apis.io/radical-ai/hosts/radical-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radical-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/radical-ai/vendors/radical-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radical-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.radical-ai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.radical-ai.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.radical-ai.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Radical-AI
- group: auth
  href: https://artifacts.apis.io/radical-ai/security/radical-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radical-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radical-ai.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.radical-ai.com/mcp
  - status: 200
    url: https://radical-ai.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Radical AI is a materials‑focused artificial intelligence company that accelerates research and development of new materials. By leveraging advanced AI models and large‑scale data, the platform helps scientists discover, design, and optimize materials faster and more efficiently. The company’s mission is to power the next generation of innovations in manufacturing, energy, and technology through smarter, data‑driven material science.
image: https://cdn.sanity.io/images/e2ja72x8/production/ece70ada8c332fe7426fdd13e581acca68fefa94-1200x630.jpg
layout: provider
modified: '2026-12-17'
name: Radical AI
nav: Providers
network: true
overview: Radical AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Materials, Science, and Innovation.
random_paper: 7
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Radical AI Domain Security
  slug: radical-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radical-ai
tags:
- Company
- Artificial Intelligence
- Materials
- Science
- Innovation
website: https://radical-ai.com
---
