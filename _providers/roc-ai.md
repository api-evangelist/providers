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
- description: Add NIST‑ranked facial age estimation to your app via a single request.
  name: Age Estimation API
  slug: age-estimation-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/roc-ai/llms/roc-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roc-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/roc-ai/hosts/roc-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roc-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/roc-ai/vendors/roc-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roc-ai-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://roc.ai/sdk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.roc.ai/
- group: auth
  href: https://artifacts.apis.io/roc-ai/security/roc-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roc-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roc.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://roc.ai/age-estimation-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://roc.ai/dev-updates
- group: company
  title: ''
  type: Blog
  url: https://roc.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://roc.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roc.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roc.ai/legal/terms-of-use
coverage:
  checked: '2026-11-23'
  detail: API documentation is HTML without a published OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 404
    url: https://api.roc.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ROC provides American-made Vision AI and biometrics software for defense, public safety, and digital commerce. Their platform unifies multimodal biometrics, video analytics, and mission intelligence, offering age estimation, face, fingerprint, iris, license‑plate recognition, gun detection, and more. Recognized by NIST and a 2026 Deloitte Technology Fast 500 award winner, ROC serves U.S. government agencies and commercial customers worldwide, emphasizing responsible AI and low bias.
image: https://roc.ai/wp-content/uploads/2026/01/homepage.jpg
layout: provider
modified: '2026-11-23'
name: ROC
nav: Providers
network: true
overview: 'ROC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vision AI, Biometrics, Defense, Public Safety, and Responsible AI.


  ROC''s developer surface includes API reference, getting-started guide, engineering blog, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 17.9
      score: 9.3
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ROC Domain Security
  slug: roc-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roc-ai
tags:
- Vision AI
- Biometrics
- Defense
- Public Safety
- Responsible AI
website: https://roc.ai/
---
