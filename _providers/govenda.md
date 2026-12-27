---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
  href: https://artifacts.apis.io/govenda/security/govenda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/govenda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/govenda/security/govenda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govenda-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/govenda/
- group: company
  title: ''
  type: Website
  url: https://www.govenda.com/
- group: commercial
  title: ''
  type: Plans
  url: https://www.govenda.com/pricing/
- group: other
  href: https://artifacts.apis.io/govenda/compliance/govenda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/govenda-compliance.yml
created: '2026-07-05'
description: Govenda (formerly BoardBookit, acquired by OnBoard in 2024) is board management and governance software - a secure board portal for scheduling and running board and committee meetings, distributing board books and documents, managing directors and members, capturing votes and minutes, and reporting to administrators. Access is delivered through web and mobile applications for board professionals, administrators, directors, and executives. As of this cataloging, Govenda does NOT publish a public or partner developer API, an API reference, or developer documentation. Integration is limited to identity and productivity connectors - single sign-on (for example Okta), Microsoft 365 in-browser collaboration, calendar connectivity, two-factor authentication, and biometric login. Any programmatic or SCIM/provisioning access would need to be arranged directly with Govenda/OnBoard sales; there is no self-serve, documented API surface to model. This entry is therefore a stub - no API endpoints
  are claimed or modeled.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govenda.png
layout: provider
modified: '2026-07-05'
name: Govenda
nav: Providers
network: true
overview: Govenda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Board Management, Governance, Meetings, and Documents.
random_paper: 20
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 6.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govenda/govenda-2026-07-25T220134.png
security:
- kind: domain-security
  name: Govenda Domain Security
  slug: govenda-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Govenda Trust Center
  slug: govenda-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: govenda
tags:
- Board Management
- Governance
- Meetings
- Documents
website: https://www.govenda.com/
---
