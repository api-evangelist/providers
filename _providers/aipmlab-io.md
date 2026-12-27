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
  href: https://artifacts.apis.io/aipmlab-io/llms/aipmlab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aipmlab-io-llms.txt
- group: other
  href: https://artifacts.apis.io/aipmlab-io/hosts/aipmlab-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aipmlab-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aipmlab-io/vendors/aipmlab-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aipmlab-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aipmlab-io/security/aipmlab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aipmlab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aipmlab.io/
- group: docs
  title: ''
  type: APIReference
  url: https://aipmlab.io/api/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aipmlab.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aipmlab.io/terms
- group: commercial
  href: https://artifacts.apis.io/aipmlab-io/terms/aipmlab-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aipmlab-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aipmlab-io/privacy/aipmlab-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aipmlab-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aipmlab-io/eligibility/aipmlab-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aipmlab-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aipmlab-io/ai-preferences/aipmlab-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aipmlab-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aipmlab-io/data-license/aipmlab-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aipmlab-io-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: MCP endpoint requires POST, blocking contract discovery
  evidence:
  - status: 405
    url: https://aipmlab.io/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-01'
description: AI PM Lab provides interactive AI product management lessons and challenges, allowing users to explore models in 3D, run real‑world scenarios, and benchmark costs. The platform offers a suite of MCP‑enabled tools for prompt engineering, cost estimation, and evaluation, targeting developers and product teams building AI‑driven products.
image: https://aipmlab.io/opengraph-image?1ddc06e2261f1f27
layout: provider
modified: '2026-11-01'
name: AI PM Lab
nav: Providers
network: true
overview: 'AI PM Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Product Management, Education, Machine Learning, and Interactive.


  AI PM Lab''s developer surface includes API reference and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aipmlab-io/aipmlab-io-2026-12-08T092254.png
security:
- kind: domain-security
  name: AI PM Lab Domain Security
  slug: aipmlab-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aipmlab-io
tags:
- Artificial Intelligence
- Product Management
- Education
- Machine Learning
- Interactive
website: https://aipmlab.io/
---
