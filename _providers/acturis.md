---
access_model:
  confidence: high
  label: Contact sales · Partner-gated integration
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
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
- group: company
  title: ''
  type: Website
  url: https://www.acturis.com/
- group: company
  title: ''
  type: About
  url: https://www.acturis.com/about-acturis/
- group: other
  title: ''
  type: Product
  url: https://www.acturis.com/product/
- group: other
  title: ''
  type: Solutions
  url: https://www.acturis.com/sector-specific-solutions/
- group: operate
  title: ''
  type: Contact
  url: https://www.acturis.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.acturis.com/faqs/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.acturis.com/case-studies/
- group: other
  title: ''
  type: Resources
  url: https://www.acturis.com/brochures/
- group: company
  title: ''
  type: Careers
  url: https://www.acturis.com/careers/
- group: other
  title: ''
  type: Accessibility
  url: https://www.acturis.com/accessibility-statement/
- group: company
  title: ''
  type: Blog
  url: https://www.acturis.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.acturis.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acturis.com/acturis-privacy-policy/
- group: auth
  title: Independent audit and accreditations — PCI DSS, SOC 1 ISAE 3402
  type: Compliance
  url: https://www.acturis.com/product/
- group: auth
  title: CSIO API Security Standards Certification + Gold Standards Certification Rating (Acturis Canada, 2026-01-26)
  type: Certifications
  url: https://acturis.ca/blog/2026/01/26/acturis-canada-inc-earns-csios-api-security-standards-certification-and-a-gold-standards-certification-rating/
- group: other
  title: Polaris imarket — Acturis for Brokers
  type: Standards
  url: https://www.polaris.co.uk/acturis/
- group: design
  href: https://artifacts.apis.io/acturis/conformance/acturis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acturis-conformance.yml
- group: design
  href: https://artifacts.apis.io/acturis/lifecycle/acturis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acturis-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/acturis/security/acturis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acturis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/acturis/llms/acturis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acturis-llms.txt
- group: other
  title: ''
  type: ParentOrganization
  url: https://acturisgroup.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acturis
- group: other
  href: https://artifacts.apis.io/acturis/privacy/acturis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acturis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acturis/compliance/acturis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/acturis-compliance.yml
created: '2026-07-25'
description: 'Acturis is a United Kingdom insurance software company founded in 2000 by David McDonald and Theo Duchen, operating the UK''s leading multi-tenant SaaS platform for general insurance brokers, insurers and MGAs. The Acturis system covers commercial and personal lines broking, e-trade and digital distribution, policy administration, claims, document management, premium finance and accounting, and it builds and runs eight of the top ten UK insurer extranets. Acturis Group extends the platform into Germany, France and Canada (through the acquisitions of Power Broker and Brovada) and reports over 100,000 users across more than 40 countries. Its API posture is partner-gated and honestly not developer-facing: acturis.com markets an "API-enabled platform" and "API capabilities" but publishes no developer portal, no API reference, no OpenAPI or Swagger definition, and no self-serve onboarding. developer.acturis.com, developers.acturis.com, docs.acturis.com and api.acturis.com do not
  resolve, and /developers, /api, /developer and /integrations all return 404. Real integration happens through commercial agreements — insurer extranet and e-trade connections, the Polaris imarket digital-trading standards Acturis has traded on since 2005, and named bilateral work such as the Aviva claims Broker API launched in December 2024, which brokers enable through an Aviva Claims Service Manager or an Acturis Account Manager rather than through any public signup.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Acturis
nav: Providers
network: true
overview: 'Acturis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Brokerage, Agency Management, and Policy Administration.


  Acturis'' developer surface includes FAQ, engineering blog, and 22 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 16.6
      score: 12.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acturis/acturis-2026-07-25T181537.png
security:
- kind: domain-security
  name: Acturis Domain Security
  slug: acturis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acturis
tags:
- Insurance
- United Kingdom
- Brokerage
- Agency Management
- Policy Administration
- Claims
- Property and Casualty
- Insurtech
- E-Trade
- MGA
website: https://www.acturis.com/
---
