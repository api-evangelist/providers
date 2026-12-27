---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.servicemax.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.ptc.com/en/products/servicemax — a different registrable domain (servicemax.com -> ptc.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 3
common:
- group: other
  title: PTC
  type: ParentCompany
  url: https://apis.io/providers/ptc/
- group: company
  title: ''
  type: Website
  url: https://www.servicemax.com
- group: other
  title: ''
  type: ProductPage
  url: https://www.ptc.com/en/products/servicemax
- group: operate
  title: ''
  type: Support
  url: https://community.servicemax.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ptc.com/en/documents/legal-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ptc.com/en/documents/legal-agreements
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ptc.com/en/about/trust-center/
- group: auth
  title: ''
  type: Security
  url: https://www.ptc.com/en/about/trust-center/
- group: agent
  href: https://artifacts.apis.io/servicemax/well-known/servicemax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servicemax-well-known.yml
- group: auth
  href: https://artifacts.apis.io/servicemax/security/servicemax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicemax-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/servicemax/security/servicemax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/servicemax-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ptc.com/en/products/servicemax
created: '2026-07-17'
description: ServiceMax is asset-centric field service management (FSM) software that helps equipment manufacturers and service organizations maximize equipment uptime, optimize technician productivity, and streamline service delivery. Its cloud platform, built natively on the Salesforce platform (ServiceMax Core and Asset 360), spans work order and workflow management, scheduling and dispatch (Service Board), preventive and predictive maintenance, contract and entitlement management, parts and inventory, offline-capable mobile tools (ServiceMax Go), real-time technician collaboration (Zinc), and customer self-service (Engage). Founded in 2007 and acquired by PTC in 2023, ServiceMax integrates with PTC's IoT and PLM portfolio (ThingWorx, Windchill) and exposes its data and workflows through the underlying Salesforce API surface rather than a standalone public developer API.
image: https://ptc-p-001.sitecorecontenthub.cloud/api/public/content/3e1780ab87ea4df98c59075789e76e83?v=ac279162
layout: provider
modified: '2026-08-08'
name: ServiceMax
nav: Providers
network: true
overview: 'ServiceMax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Field Service Management, Asset Management, and Salesforce.


  ServiceMax''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/servicemax/servicemax-2026-09-02T155033.png
security:
- kind: domain-security
  name: ServiceMax Domain Security
  slug: servicemax-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ServiceMax Vulnerability Disclosure
  slug: servicemax-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: ServiceMax Trust Center
  slug: servicemax-trust-center
  summary_line: trust center published
slug: servicemax
tags:
- Company
- Enterprise Software
- Field Service Management
- Asset Management
- Salesforce
- Maintenance
- Service Management
- Mobile Workforce
- IoT
website: https://www.servicemax.com
---
