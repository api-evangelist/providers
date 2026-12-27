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
- group: company
  title: ''
  type: Website
  url: https://cruxocm.com/
- group: operate
  title: ''
  type: Support
  url: https://cruxocm.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cruxocm.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://cruxocm.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://cruxocm.com/security/
- group: auth
  href: https://artifacts.apis.io/crux-ocm/security/crux-ocm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crux-ocm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crux-ocm/security/crux-ocm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crux-ocm-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/crux-ocm/conformance/crux-ocm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crux-ocm-conformance.yml
- group: company
  title: ''
  type: About
  url: https://cruxocm.com/about-us/
- group: other
  href: https://artifacts.apis.io/crux-ocm/privacy/crux-ocm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crux-ocm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crux-ocm/compliance/crux-ocm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crux-ocm-compliance.yml
created: '2026-07-17'
description: CruxOCM builds AI-powered automation software for industrial control-room operations in the energy-infrastructure sector. Its Industrial Automation Hub (IAH) delivers closed-loop automation on top of existing SCADA and DCS systems to increase pipeline throughput, cut operating and energy costs, and improve safety without replacing installed control infrastructure. The product family includes pipeBOT, gatherBOT, draBOT, maxOPT, leanOPT, and powerOPT, supported by a Deployment Manager, Log Analyser, and real-time Status Dashboard. Founded by control-room engineers and operators (CEO Vicki Knott, co-founder Roger Shirt) and headquartered in Calgary, Alberta, the company raised a $17M Series A led by Microsoft's M12 and serves midstream operators including ONEOK, Delek US, Enbridge, HF Sinclair, and Alliance Pipeline. It was surfaced as a Techstars portfolio company and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crux-ocm.png
layout: provider
modified: '2026-08-08'
name: Crux OCM
nav: Providers
network: true
overview: 'Crux OCM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial Automation, Pipeline Operations, Energy, and SCADA.


  Crux OCM''s developer surface includes support and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 13.2
      score: 22.2
      weight: 0.15
    base: 13.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crux-ocm/crux-ocm-2026-07-25T210825.png
security:
- kind: domain-security
  name: Crux OCM Domain Security
  slug: crux-ocm-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Crux OCM Vulnerability Disclosure
  slug: crux-ocm-vulnerability-disclosure
  summary_line: contact published
slug: crux-ocm
tags:
- Company
- Industrial Automation
- Pipeline Operations
- Energy
- SCADA
- Control Systems
- Midstream
- Industrial Control
website: https://cruxocm.com/
---
