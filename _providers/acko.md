---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Acko Agentic Access
  operation_count: 3
  slug: acko-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://apisetu.gov.in/acko/v3
  baseurl_source: declared
  description: The APIs API from Acko — 3 operation(s) for apis.
  name: Acko APIs API
  phrasing_intents:
  - id: cripc
    intent: Verify a car insurance policy
    question: How do I verify a car insurance policy with a transaction ID?
  - id: hlipc
    intent: Verify a health insurance policy
    question: How do I verify a health insurance policy with a transaction ID?
  - id: twipc
    intent: Verify a two-wheeler insurance policy
    question: How do I verify a two-wheeler insurance policy with a transaction ID?
  phrasing_ops: 3
  slug: acko-apis-api
artifact_total: 9
collections:
- collection_type: open
  name: Acko General Insurance Limited APIs API
  slug: open-acko-apis-api
common:
- group: other
  href: https://artifacts.apis.io/acko/capabilities/acko-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/acko-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/acko/overlays/acko-apisetu-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acko-apisetu-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/acko/agentic-access/acko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acko/authentication/acko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acko-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acko/authentication/acko-authentication.yml
  title: ''
  type: API Keys
  url: authentication/acko-authentication.yml
- group: design
  href: https://artifacts.apis.io/acko/conventions/acko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acko-conventions.yml
- group: design
  href: https://artifacts.apis.io/acko/errors/acko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acko/conformance/acko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acko-conformance.yml
- group: design
  href: https://artifacts.apis.io/acko/data-model/acko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acko-data-model.yml
- group: design
  href: https://artifacts.apis.io/acko/lifecycle/acko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acko-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/acko/mcp/acko-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/acko-mcp.yml
- group: agent
  href: https://artifacts.apis.io/acko/llms/acko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acko-llms.txt
- group: agent
  href: https://artifacts.apis.io/acko/well-known/acko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/acko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/acko/security/acko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.acko.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.acko.com/enterprise/documentation/enterprise.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.acko.com/enterprise/documentation/enterprise.html
- group: company
  title: ''
  type: Blog
  url: https://www.acko.com/articles/
- group: operate
  title: ''
  type: Support
  url: https://www.acko.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acko.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acko.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.acko.com/about-us/
- group: commercial
  href: https://artifacts.apis.io/acko/terms/acko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acko/privacy/acko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acko/eligibility/acko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acko-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acko/data-license/acko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acko-data-license.yml
created: '2026-07-17'
description: Acko (ACKO Technology & Services Private Limited) is an Indian digital-first general insurance company founded in 2016 and headquartered in Bengaluru, Karnataka. Acko sells car, bike, health, term life and travel insurance entirely online, along with group health and personal-accident cover and embedded insurance for partners. It is a portfolio company of Accel. Acko exposes insurance policy certificates to citizens through India's government API Setu / DigiLocker platform (car, health and two-wheeler certificate fetch), and operates a separate enterprise/partner issuance API covering token generation, Loan-Shield, Trip, GIG, Health, House, Credit Life, Fire, Cyber and Electronics products plus policy and claims management.
image: https://www.acko.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Acko
nav: Providers
network: true
overview: 'Acko publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: APIs API. Tagged areas include Company, Consumer, Insurance, Insurtech, and Financial Services.


  The Acko catalog on APIs.io includes 1 Spectral governance ruleset.


  Acko''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 22 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Acko API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: acko-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 16.6
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 36.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 37.5
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/acko/acko-2026-07-25T181503.png
security:
- kind: authentication
  name: Acko Authentication
  slug: acko-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Acko Domain Security
  slug: acko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fetch an Acko car insurance certificate
  slug: acko-fetch-car-insurance-certificate
- name: Fetch an Acko health insurance certificate
  slug: acko-fetch-health-insurance-certificate
- name: Fetch an Acko two-wheeler insurance certificate
  slug: acko-fetch-two-wheeler-insurance-certificate
slug: acko
tags:
- Company
- Consumer
- Insurance
- Insurtech
- Financial Services
- Digital Insurance
- India
- Embedded Insurance
website: http://www.acko.com
---
