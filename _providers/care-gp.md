---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/care-gp/hosts/care-gp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/care-gp-hosts.yml
- group: build
  href: https://artifacts.apis.io/care-gp/integrations/care-gp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/care-gp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/care-gp/vendors/care-gp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/care-gp-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.caregp.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caregp.com.au/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.caregp.com.au/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caregp.com.au/privacy-policy
- group: auth
  href: https://artifacts.apis.io/care-gp/security/care-gp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/care-gp-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/care-gp/plans/care-gp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/care-gp-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/care-gp/security/care-gp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/care-gp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caregp.com.au/
- group: start
  title: ''
  type: Login
  url: https://agent.caregp.com.au/login
- group: commercial
  title: ''
  type: Pricing
  url: https://caregp.com.au/pricing
- group: auth
  title: ''
  type: Compliance
  url: https://caregp.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caregp/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CareGP-aus
- group: other
  href: https://artifacts.apis.io/care-gp/compliance/care-gp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/care-gp-compliance.yml
coverage:
  checked: '2026-12-13'
  detail: Care GP offers a SaaS product for clinics but provides no public developer portal, API documentation, or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.caregp.com.au/
  reason: tenant-only
  state: none
created: '2026-07-17'
description: Care GP is a Sydney-based healthcare technology company (Y Combinator Summer 2026) building a suite of AI agents that automate the administrative and operational work of Australian general practice clinics. Its products include Samantha (medical document allocation that files inbound emails, faxes, and scans), Veronica (24/7 inbound and outbound phone and booking management), and a Billing beta for billing and debt-collection automation. Care GP states it is ISO 27001 certified with onshore Australian data storage, multi-factor authentication, and encryption, and reports serving 400+ clinic operators. As of this enrichment pass the company exposes a customer web application (agent.caregp.com.au) but no public developer portal, API documentation, or OpenAPI definition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/care-gp.png
layout: provider
modified: '2026-07-18'
name: Care GP
nav: Providers
network: true
overview: 'Care GP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Artificial Intelligence, and AI Agents.


  Care GP''s developer surface includes pricing, YouTube channel, and 15 more developer resources.'
plans:
- name: Care GP Plans Pricing
  plan_count: 3
  slug: care-gp-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 21.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 23.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/care-gp/care-gp-2026-07-25T204525.png
security:
- kind: domain-security
  name: Care GP Domain Security
  slug: care-gp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Care GP Vulnerability Disclosure
  slug: care-gp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: care-gp
tags:
- Company
- Healthcare
- Health Tech
- Artificial Intelligence
- AI Agents
- Primary Care
- Medical Practice
- Automation
- Australia
- Y Combinator
website: https://caregp.com.au/
---
