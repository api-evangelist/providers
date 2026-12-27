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
  title: ''
  type: Compliance
  url: https://careswift.com/security
- group: other
  href: https://artifacts.apis.io/careswift/hosts/careswift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careswift-hosts.yml
- group: other
  href: https://artifacts.apis.io/careswift/vendors/careswift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careswift-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careswift.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://careswift.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careswift.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/careswift
- group: auth
  href: https://artifacts.apis.io/careswift/security/careswift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/careswift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/careswift/security/careswift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careswift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.careswift.com/
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found at the API host.
  evidence:
  - status: 404
    url: https://api.careswift.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: CareSwift provides EMS Narrative Software for agencies, enabling crews to address missing or unclear details in emergency medical reports and draft editable narratives that conform to agency standards. The platform helps providers review and copy narratives into existing ePCR systems, improving documentation accuracy and efficiency for emergency response teams.
layout: provider
modified: '2026-12-13'
name: CareSwift
nav: Providers
network: true
overview: CareSwift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EMS, Narrative Software, Healthcare, and Emergency Response.
random_paper: 8
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 12.1
      score: 16.4
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 14.3
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CareSwift Domain Security
  slug: careswift-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: CareSwift Trust Center
  slug: careswift-trust-center
  summary_line: HIPAA
slug: careswift
tags:
- Company
- EMS
- Narrative Software
- Healthcare
- Emergency Response
website: https://www.careswift.com/
---
