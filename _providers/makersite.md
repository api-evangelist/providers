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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://makersite.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://makersite.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://makersite.io/insights/
- group: operate
  title: ''
  type: Support
  url: https://makersite.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makersite.io/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://makersite.io/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/makersite/security/makersite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makersite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://makersite.io/your-data-in-safe-hands/
- group: auth
  title: ''
  type: Compliance
  url: https://makersite.io/your-data-in-safe-hands/
- group: auth
  href: https://artifacts.apis.io/makersite/security/makersite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makersite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/makersite/llms/makersite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makersite-llms.txt
- group: agent
  href: https://artifacts.apis.io/makersite/well-known/makersite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makersite-well-known.yml
- group: other
  href: https://artifacts.apis.io/makersite/compliance/makersite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/makersite-compliance.yml
created: '2026-07-17'
description: Makersite is an AI-powered Product Lifecycle Intelligence platform that helps manufacturers manage product sustainability, cost, and compliance by connecting products to deep-tier supply chain, material, and chemical data. The platform automates lifecycle assessments (LCA) and product carbon footprint (PCF) calculations, supports eco-design and cost optimization, and produces regulatory reporting such as EU Taxonomy and CBAM. It integrates with enterprise CAD, ERP, and PLM systems (PTC Windchill, Siemens Teamcenter, Autodesk, ANSYS). Makersite is a portfolio company of Partech. As of this enrichment pass it publishes no public developer API or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/makersite.png
layout: provider
modified: '2026-07-20'
name: Makersite
nav: Providers
network: true
overview: 'Makersite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Product Lifecycle, Supply Chain, and Compliance.


  Makersite''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makersite/makersite-2026-07-25T225948.png
security:
- kind: domain-security
  name: Makersite Domain Security
  slug: makersite-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Makersite Vulnerability Disclosure
  slug: makersite-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Makersite Trust Center
  slug: makersite-trust-center
  summary_line: ISO 27001:2022, TISAX, GDPR
slug: makersite
tags:
- Company
- Sustainability
- Product Lifecycle
- Supply Chain
- Compliance
- Carbon Footprint
- Life Cycle Assessment
- Manufacturing
website: https://makersite.io/
---
