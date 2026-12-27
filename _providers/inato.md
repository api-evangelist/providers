---
access_model:
  confidence: medium
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.inato.com/for-sites
  - https://www.inato.com/contact-us
  - plans/inato-plans-pricing.yml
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://inato.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.inato.com/
- group: operate
  title: ''
  type: Support
  url: https://support.inato.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.inato.com/
- group: company
  title: ''
  type: Blog
  url: https://www.inato.com/blogs
- group: start
  title: ''
  type: SignUp
  url: https://marketplace.inato.com/login
- group: start
  title: ''
  type: Login
  url: https://marketplace.inato.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inato.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inato.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/inato/security/inato-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inato-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://support.inato.com/data-security
- group: auth
  title: ''
  type: Security
  url: https://support.inato.com/data-security
- group: auth
  href: https://artifacts.apis.io/inato/security/inato-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inato-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inato/security/inato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inato-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.inato.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.inato.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inato/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inato
- group: build
  href: https://artifacts.apis.io/inato/integrations/inato-downstream-integrations.yml
  title: ''
  type: Integrations
  url: integrations/inato-downstream-integrations.yml
- group: design
  href: https://artifacts.apis.io/inato/conformance/inato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inato-conformance.yml
- group: build
  href: https://artifacts.apis.io/inato/packages/inato-packages.yml
  title: ''
  type: Packages
  url: packages/inato-packages.yml
- group: agent
  href: https://artifacts.apis.io/inato/llms/inato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inato-llms.txt
- group: commercial
  href: https://artifacts.apis.io/inato/plans/inato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inato-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inato/lifecycle/inato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inato-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/inato/terms/inato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inato/privacy/inato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inato/compliance/inato-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inato-compliance.yml
- group: other
  href: https://artifacts.apis.io/inato/eligibility/inato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inato-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inato/ai-preferences/inato-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inato-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inato/data-license/inato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inato-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Inato ships software only as an end-user web application at marketplace.inato.com; api.inato.com, developer.inato.com and docs.inato.com have no DNS record at all, and the only machine-to-machine documentation on its support host describes the calls Inato makes INTO CRIO's and eClinPro's APIs rather than any API of its own.
  evidence:
  - status: 404
    url: https://www.inato.com/openapi.json
  - status: 404
    url: https://marketplace.inato.com/api/graphql
  - status: 404
    url: https://inato.com/.well-known/agent-card.json
  - status: 200
    url: https://support.inato.com/docs/crio-integration-reference.html
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Inato is a Paris-based clinical trials technology company (founded 2016) operating an AI-powered marketplace that connects pharmaceutical sponsors, community research sites, and patients to run faster, more inclusive clinical trials. Sponsors post upcoming trials and site needs; the platform uses AI for site selection, feasibility, patient pre-screening, and enrollment optimization, giving the 95% of community-based research sites that historically run few trials a way to participate. The marketplace spans 6,000+ research sites across 50+ countries and is used by leading pharma sponsors. Inato publishes no API of its own — no OpenAPI, SDK, MCP server or developer portal — but it is a substantial API CONSUMER: it ingests patient records from site EHRs over read-only bulk FHIR (Epic, Athena, ModMed, eClinicalWorks, Practice Fusion, AdvancedMD, Office Ally, NextGen) and syncs subject status bi-directionally with site CTMS platforms (CRIO, eClinPro), documenting those outbound
  calls endpoint by endpoint on its own support host. Surfaced in the API Evangelist network as a company profile via the obvious-ventures portfolio.'
image: https://cdn.prod.website-files.com/68c165ec9c8a75268ff69a2d/69b3a8be042ee81493120fc1_opengraph.jpg
layout: provider
modified: '2026-08-17'
name: Inato
nav: Providers
network: true
overview: 'Inato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Life Sciences, and Pharmaceuticals.


  Inato''s developer surface includes documentation, support, engineering blog, signup flow, and 26 more developer resources.'
plans:
- name: Inato Plans Pricing
  plan_count: 0
  slug: inato-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 12.1
      score: 29.3
      weight: 0.15
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inato/inato-2026-07-25T222216.png
security:
- kind: domain-security
  name: Inato Domain Security
  slug: inato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inato Vulnerability Disclosure
  slug: inato-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Inato Trust Center
  slug: inato-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: inato
tags:
- Company
- Clinical Trials
- Healthcare
- Life Sciences
- Pharmaceuticals
- Clinical Research
- Marketplace
- Artificial Intelligence
website: https://inato.com
---
