---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: Credential-gated MDM API that lets an approved third-party asset or device-management system pull an inventory list of devices (iPads, Macs, Apple TVs) managed in Securly MDM. Access is provisioned pe
  name: Securly MDM Device Inventory API
  provenance: modeled
  slug: securly-mdm-device-inventory-api
- description: Credential-gated MDM API that lets an approved third-party system assign or unassign students to and from devices managed in Securly MDM. Uses the same per-tenant API connection credentials (Client ID
  name: Securly MDM Student Assignment API
  provenance: modeled
  slug: securly-mdm-student-assignment-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.securly.com/feed/
- group: auth
  href: https://artifacts.apis.io/securly/security/securly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/securly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/securly/security/securly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.securly.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/securly
- group: docs
  title: ''
  type: Documentation
  url: https://docs.securly.com/
- group: operate
  title: ''
  type: Support
  url: https://support.securly.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/securly/plans/securly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securly-plans-pricing.yml
created: '2026-07-04'
description: Securly is a K-12 student safety company whose platform spans web filtering, device management (MDM), classroom management, and student wellness/self-harm and threat monitoring across the web, email, and cloud drives. Securly is deployed by school districts and integrates with the school technology stack - Google Workspace, Microsoft 365/Entra, Apple School Manager, and Student Information Systems via the OneRoster and rostering standards. Securly's public developer surface is limited and access-gated - it primarily CONSUMES rostering and identity APIs from external systems rather than exposing a documented public developer API. The one provider-exposed API is a credential-gated Securly MDM API used by third-party device/asset systems to pull device inventory and assign or unassign students to devices; its endpoints and base URL are provisioned per tenant and are not publicly documented as a reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/securly.png
layout: provider
modified: '2026-10-06'
name: Securly
nav: Providers
network: true
overview: 'Securly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include K-12, Education, EdTech, Student Safety, and Web Filtering.


  Securly''s developer surface includes documentation, support, and 6 more developer resources.'
plans:
- name: Securly Plans Pricing
  plan_count: 0
  slug: securly-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/securly/securly-2026-09-02T154725.png
security:
- kind: domain-security
  name: Securly Domain Security
  slug: securly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Securly Vulnerability Disclosure
  slug: securly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: securly
tags:
- K-12
- Education
- EdTech
- Student Safety
- Web Filtering
- Device Management
- MDM
- Wellness Monitoring
- Rostering
- OneRoster
- Gated API
website: https://www.securly.com/
---
