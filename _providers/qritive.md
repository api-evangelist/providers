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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qritive/llms/qritive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qritive-llms.txt
- group: agent
  href: https://artifacts.apis.io/qritive/well-known/qritive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qritive-well-known.yml
- group: other
  href: https://artifacts.apis.io/qritive/hosts/qritive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qritive-hosts.yml
- group: other
  href: https://artifacts.apis.io/qritive/vendors/qritive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qritive-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qritive.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qritive.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qritive
- group: auth
  href: https://artifacts.apis.io/qritive/security/qritive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qritive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qritive/security/qritive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qritive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qritive.com
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: error
    url: https://api.qritive.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Qritive is a healthcare technology company that delivers AI‑powered digital pathology solutions. Its platform offers a suite of AI modules—including QAi Prostate, colon cancer detection, lymph node metastasis analysis, and biomarker assessment—to help pathologists identify, grade, and classify cancer with high precision and rapid turnaround. Designed to be hardware‑agnostic, Qritive’s tools integrate seamlessly with existing digital pathology workflows and major pathology systems, enabling clinicians worldwide to improve diagnostic accuracy and efficiency. The company also provides a cloud‑based Pantheon™ ecosystem for collaborative analysis and supports compliance and security standards across its offerings.
layout: provider
modified: '2026-12-20'
name: Qritive
nav: Providers
network: true
overview: Qritive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Digital Pathology, Diagnostics, and Company.
random_paper: 12
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 12.1
      score: 16.8
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qritive Domain Security
  slug: qritive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qritive Trust Center
  slug: qritive-trust-center
  summary_line: trust center published
slug: qritive
tags:
- Healthcare
- Artificial Intelligence
- Digital Pathology
- Diagnostics
- Company
website: https://www.qritive.com
---
