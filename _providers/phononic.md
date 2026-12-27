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
- group: auth
  href: https://artifacts.apis.io/phononic/security/phononic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phononic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phononic.com/
- group: operate
  title: ''
  type: Support
  url: https://phononic.com/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://phononic.com/intelligence-hub/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phononic.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phononic.com/sales-terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/phononic/llms/phononic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phononic-llms.txt
- group: design
  href: https://artifacts.apis.io/phononic/conformance/phononic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phononic-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/phononic/terms/phononic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phononic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phononic/privacy/phononic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phononic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phononic/eligibility/phononic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phononic-eligibility.yml
coverage:
  checked: '2026-08-05'
  detail: Phononic markets "API-accessible control firmware" with "Redfish-compatible open-source interfaces" on its Thermal Kit product page, but publishes no reference, no spec and no developer portal anywhere on phononic.com - the page ends at a customer-support contact form, and the one API host that does exist, api.phononic.com, answers every path with a Cloudflare managed challenge.
  evidence:
  - status: 200
    url: https://phononic.com/predictive-cooling-software-firmware-redfish-compatible/
  - status: 404
    url: https://phononic.com/developers
  - status: 404
    url: https://phononic.com/redfish/v1
  - status: 403
    url: https://api.phononic.com/openapi.json
  - status: 200
    url: https://phononic.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: Phononic is a Durham, North Carolina solid-state cooling company founded by CEO Tony Atti that replaces compressor-based refrigeration with semiconductor thermoelectric devices. Its products cool optical and fiber transceivers, co-packaged optics, GPU high-bandwidth memory, LiDAR sensors, medical and vaccine cold chain, grocery retail merchandising and HVAC. The current focus is AI data centers, where the Thermal Kit and Thermal Fabric combine thermoelectric cooling chips with embedded control firmware that the company markets as API-accessible and Redfish-compatible, delivering millisecond thermal response plus real-time telemetry and analytics. Phononic publishes no public developer portal, API reference or machine-readable specification; technical access runs through sales and customer support.
image: https://phononic.com/wp-content/uploads/cropped-favicon-270x270.png
layout: provider
modified: '2026-08-05'
name: Phononic
nav: Providers
network: true
overview: 'Phononic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Cooling, and Thermal Management.


  Phononic''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phononic/phononic-2026-09-02T151205.png
security:
- kind: domain-security
  name: Phononic Domain Security
  slug: phononic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phononic
tags:
- Company
- Semiconductors
- Hardware
- Cooling
- Thermal Management
- Data Center
- Artificial Intelligence
- Optoelectronics
- Sustainability
- Manufacturing
website: https://phononic.com/
---
