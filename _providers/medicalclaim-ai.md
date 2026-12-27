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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/medicalclaim-ai/llms/medicalclaim-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medicalclaim-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/medicalclaim-ai/hosts/medicalclaim-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medicalclaim-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/medicalclaim-ai/vendors/medicalclaim-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medicalclaim-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/medicalclaim-ai/security/medicalclaim-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medicalclaim-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medicalclaim.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medicalclaim.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medicalclaim.ai/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://medicalclaim.ai/contact/
- group: company
  title: ''
  type: Blog
  url: https://medicalclaim.ai/articles/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.medicalclaim.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MedicalClaim.ai provides pre‑submission claims intelligence, allowing healthcare providers to assess denial risk, bundling conflicts, MUE limits, and reimbursement ranges before filing claims. Leveraging over 550,000 billing codes from eight CMS datasets, the platform offers real‑time analytics, code look‑ups, and procedure coverage tools to help clinicians and billing teams optimize documentation and avoid costly denials.
layout: provider
modified: '2026-11-18'
name: MedicalClaim.ai
nav: Providers
network: true
overview: 'MedicalClaim.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Billing, Artificial Intelligence, and Claims.


  MedicalClaim.ai''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 16.6
      score: 7.2
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medicalclaim-ai/medicalclaim-ai-2026-12-08T230552.png
security:
- kind: domain-security
  name: MedicalClaim.ai Domain Security
  slug: medicalclaim-ai-domain-security
  summary_line: TLSv1.3
slug: medicalclaim-ai
tags:
- Company
- Healthcare
- Billing
- Artificial Intelligence
- Claims
website: https://medicalclaim.ai/
---
