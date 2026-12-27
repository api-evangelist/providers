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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/pcrzero-com/security/pcrzero-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pcrzero-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pcrzero-com/llms/pcrzero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pcrzero-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pcrzero-com/well-known/pcrzero-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pcrzero-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pcrzero-com/well-known/pcrzero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pcrzero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pcrzero-com/hosts/pcrzero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pcrzero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pcrzero-com/vendors/pcrzero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pcrzero-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pcrzero-com/packages/pcrzero-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pcrzero-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pcrzero-com/packages/pcrzero-com-packages.yml
  title: ''
  type: Packages
  url: packages/pcrzero-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pcrzero.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pcrzero.com/privacy
- group: auth
  href: https://artifacts.apis.io/pcrzero-com/security/pcrzero-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pcrzero-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pcrzero-com/security/pcrzero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pcrzero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pcrzero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pcrzero.com/learn
- group: other
  title: ''
  type: Payments
  url: https://pcrzero.com/payments
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.pcrzero.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PCRZERO provides a platform to verify enclave attestations and issue dual‑signed receipts that can be checked offline forever. The service offers free verification of cryptographic proofs and paid issuance of receipts for agents moving money. It aims to eliminate trust in third‑party services by delivering verifiable evidence that an enclave ran specific code, with a transparent, open‑source front‑end hosted on Vercel.
layout: provider
modified: '2026-11-20'
name: PCRZERO
nav: Providers
network: true
overview: 'PCRZERO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Blockchain, Cryptography, Verification, and Payments.


  PCRZERO''s developer surface includes documentation and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 19.5
      score: 21.0
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.37
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PCRZERO Domain Security
  slug: pcrzero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PCRZERO Vulnerability Disclosure
  slug: pcrzero-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pcrzero-com
tags:
- Security
- Blockchain
- Cryptography
- Verification
- Payments
website: https://pcrzero.com/
---
