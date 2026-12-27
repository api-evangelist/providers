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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ethoslending offers a fintech platform for loan origination and servicing, but no machine‑readable API spec was found.
  name: Ethoslending API
  slug: ethoslending-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ethoslending/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ethoslending/llms/ethoslending-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethoslending-llms.txt
- group: agent
  href: https://artifacts.apis.io/ethoslending/well-known/ethoslending-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ethoslending-well-known.yml
- group: other
  href: https://artifacts.apis.io/ethoslending/hosts/ethoslending-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ethoslending-hosts.yml
- group: other
  href: https://artifacts.apis.io/ethoslending/vendors/ethoslending-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ethoslending-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ethoslending.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ethoslending.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ethoslending.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ethoslending/security/ethoslending-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethoslending-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ethoslending.com
coverage:
  checked: '2026-12-01'
  detail: The provider's website serves only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.ethoslending.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Ethoslending provides a fintech platform that enables lenders to originate, underwrite, and service loans through a digital API. The service focuses on small‑business and consumer lending, offering endpoints for loan applications, credit assessments, repayment schedules, and reporting. Ethoslending emphasizes compliance, security, and integration simplicity for partners seeking to embed lending capabilities into their products.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/attachments/og-images/1bc2b51d-4c06-4739-9265-3460ec6e9350?Expires=1771109671&GoogleAccessId=go-api-on-aws%40gpt-engineer-390607.iam.gserviceaccount.com&Signature=Cix89ExHPPAWvjorF2wn12ydzmQXo24W0ryMa0gRwZbnUje0XlhCClrvX3iRLci%2BCRxkhYEHdKZjp0s4JmzIWQDE%2BBQLlst2DzSdK2Em5nhGzRfQb9%2FRk0lqkGccX2jSp5Jsteituo48sYUR%2Fi%2BNBfE3e1iqlncQHhEPhgRKMhL%2BJMFg5mDyA8mnaZTaJiBsplTWiF%2FZeWrz4caMJbefyD3Qj2NlON8Dc9awoV9LVRb5Hs4tw0siNueCotvu6uSaiCJJwOuX%2FENg9oFMeIasdjzfirFvbUMtUDloixyEuE0M%2BL%2Fo6SLaeo5JYTVYHNP0RqMF8nfT0SGEy1JCuUJH5A%3D%3D
layout: provider
modified: '2026-12-01'
name: Ethoslending
nav: Providers
network: true
overview: Ethoslending is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Lending, Loans, and Small Business.
random_paper: 4
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ethoslending Domain Security
  slug: ethoslending-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ethoslending
tags:
- Fintech
- Lending
- Loans
- Small Business
website: https://www.ethoslending.com
---
