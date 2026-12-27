---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.concertai.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.concertai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.concertai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.concertai.com/support-page
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concertai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concertai.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://login.precision.concertai.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.concertai.com/contact-us
- group: company
  title: ''
  type: News
  url: https://www.concertai.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.concertai.com/careers
- group: agent
  href: https://artifacts.apis.io/concertai/well-known/concertai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concertai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/concertai/authentication/concertai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concertai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/concertai/scopes/concertai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/concertai-scopes.yml
- group: other
  href: https://artifacts.apis.io/concertai/well-known/concertai-precision-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/concertai-precision-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/concertai/conformance/concertai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concertai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/concertai/security/concertai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concertai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/concertai/llms/concertai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concertai-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/concertai_stock/
- group: commercial
  href: https://artifacts.apis.io/concertai/terms/concertai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concertai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concertai/privacy/concertai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concertai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concertai/eligibility/concertai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concertai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/concertai/ai-preferences/concertai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/concertai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/concertai/data-license/concertai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concertai-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: TeraRecon's Eureka AI-partner onboarding portal is the only developer-facing surface ConcertAI describes anywhere, and the only route to it is a "Become A TeraRecon Partner" contact form; concertai.com itself resolves no developer, docs or api subdomain and serves 404 for every spec and llms.txt path.
  evidence:
  - status: 200
    url: https://www.terarecon.com/ai-partners
  - status: 404
    url: https://www.concertai.com/openapi.json
  - status: 404
    url: https://www.concertai.com/llms.txt
  - status: 200
    url: https://auth.precision.concertai.com/.well-known/openid-configuration
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: ConcertAI is a healthcare AI and real-world data company serving oncology and other complex disease areas. Founded in 2018 and headquartered in Boston and Plymouth Meeting, Pennsylvania, it combines curated real-world clinical, genomic and imaging data with applied AI for life sciences, biopharma and provider organizations. Its portfolio includes the CARA AI engine, the Precision Suite (Precision360, Precision Explorer, Translational360, Patient360), the CancerLinQ Suite acquired from ASCO, clinical trial products (ACT, TriaLinQ, Precision Trials), commercial products (Cadence Suite, Data Foundry, Precision GTM), and the TeraRecon enterprise imaging and Eureka Clinical AI platform. ConcertAI publishes no public developer portal, API reference or machine-readable specification; platform access is through the authenticated Precision application and integration is arranged through a partner/sales motion.
image: https://www.concertai.com/hubfs/ConcertAI%20Cover%202%20(1).png
layout: provider
modified: '2026-10-06'
name: ConcertAI
nav: Providers
network: true
overview: 'ConcertAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Artificial Intelligence, and Real-World Data.


  ConcertAI''s developer surface includes engineering blog, support, product news, authentication, and 19 more developer resources.'
random_paper: 32
scopes:
- name: ConcertAI Scopes
  scope_count: 14
  slug: concertai-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 12.1
      score: 23.0
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concertai/concertai-2026-09-02T145133.png
security:
- kind: authentication
  name: ConcertAI Authentication
  slug: concertai-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: ConcertAI Domain Security
  slug: concertai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: concertai
tags:
- Company
- Healthcare
- Oncology
- Artificial Intelligence
- Real-World Data
- Clinical Trials
- Life Sciences
- Medical Imaging
- Health Data
website: https://www.concertai.com/
---
