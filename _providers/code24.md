---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'mConsole is CODE24''s modern EPD (electronic health record). CODE24 states that the record has a software interface (API) with which other care systems can read and write care data back into mConsole, '
  name: mConsole EPD API
  slug: mconsole-epd-api
- description: Connect24 is CODE24's data-transformation service. CODE24 documents it as using a FHIR REST API for reading and writing information, collecting and transforming patient health data in line with the Du
  name: Connect24 FHIR API
  slug: connect24-fhir-api
- description: Router24 is CODE24's DVA (dienstverlener zorgaanbieders) solution under the Dutch MedMij afsprakenstelsel. CODE24 states that Router24 fulfils both the authentication role and the resource-server role
  name: Router24 MedMij DVA
  slug: router24-medmij-dva
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.code24.nl/rss.xml
- group: auth
  href: https://artifacts.apis.io/code24/security/code24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code24-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.code24.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://www.code24.nl/epd-koppelingen-en-integraties
- group: operate
  title: ''
  type: Support
  url: https://support.code24.nl
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.code24.nl
- group: start
  title: ''
  type: Login
  url: https://klanten.code24.nl
- group: company
  title: ''
  type: Blog
  url: https://blog.code24.nl
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/code24-nl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.code24.nl/privacyverklaring
- group: auth
  title: ''
  type: Security
  url: https://www.code24.nl/kwetsbaarheid-melden
- group: operate
  title: ''
  type: Contact
  url: https://www.code24.nl/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.code24.nl/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/code24/
- group: design
  href: https://artifacts.apis.io/code24/lifecycle/code24-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/code24-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/code24/conformance/code24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code24-conformance.yml
- group: auth
  href: https://artifacts.apis.io/code24/conformance/code24-conformance.yml
  title: ''
  type: Compliance
  url: conformance/code24-conformance.yml
- group: auth
  href: https://artifacts.apis.io/code24/security/code24-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/code24-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/code24/llms/code24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code24-llms.txt
- group: commercial
  href: https://artifacts.apis.io/code24/plans/code24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/code24-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/code24/rate-limits/code24-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/code24-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/code24/privacy/code24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/code24-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: CODE24 states plainly that mConsole has a read/write API and that Connect24 is a FHIR REST API, but every reference for them sits behind a customer login — klanten.code24.nl 303-redirects every anonymous request to /login and support.code24.nl lands on an Atlassian Jira Service Management sign-in — while www.code24.nl is a Squarespace marketing site with no developer section and no api./developer./docs. subdomain resolving.
  evidence:
  - status: 303
    url: https://klanten.code24.nl/.well-known/openid-configuration
  - status: 200
    url: https://support.code24.nl/
  - status: 404
    url: https://www.code24.nl/openapi.json
  - status: 200
    url: https://www.code24.nl/epd-koppelingen-en-integraties
  reason: customer-only-docs
  state: gated
created: '2026-09-02'
description: 'CODE24 B.V. is a Dutch healthcare software company in Alkmaar that builds mConsole, a modern, modular electronic health record (EPD) for care and mental-health (GGZ) organisations, together with a family of "24" modules — Lab24, Opname24 (admissions), CrisisMonitor24, CTB24, Connect24, Router24, Dynaform24, Financieel24 and DataWarehouse24. Its architectural position is that a modern EPD must be open: care data is stored in standardised form using openEHR archetypes and Dutch zibs (zorginformatiebouwstenen), and every record is readable and writable through a software interface (API) so other care systems can be integrated without duplicate data entry. Connect24 exposes a FHIR REST API for collecting and transforming patient data to the Dutch MedMij standard; Router24 is a MedMij-qualified DVA that performs the authentication and resource-server roles for routing data to personal health environments (PGOs). CODE24 is also a Value Added Reseller of the Cadasto openEHR open data
  platform. The API surface is real but commercial: no developer portal, no public API reference and no machine-readable contract are published on any CODE24 host.'
image: https://images.squarespace-cdn.com/content/62ac82df30de9f006ca4a9b6/66dbfa59-47b3-4354-8491-fa6de60ac444/CODE24_logo.png
layout: provider
modified: '2026-10-06'
name: Code24
nav: Providers
network: true
overview: 'Code24 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, openEHR, and FHIR.


  Code24''s developer surface includes documentation, support, engineering blog, FAQ, and 18 more developer resources.'
plans:
- name: Code24 Plans Pricing
  plan_count: 0
  slug: code24-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Code24 Rate Limits
  slug: code24-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 12.1
      score: 29.0
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/code24/code24-2026-10-11T103112.png
security:
- kind: domain-security
  name: Code24 Domain Security
  slug: code24-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Code24 Vulnerability Disclosure
  slug: code24-vulnerability-disclosure
  summary_line: contact published
slug: code24
tags:
- Company
- Healthcare
- Electronic Health Records
- openEHR
- FHIR
- Med Mij
- Interoperability
- Mental Health
- Netherlands
- Health Data
website: https://www.code24.nl/
---
