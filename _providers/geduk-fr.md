---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Geduk LMS platform, providing endpoints for courses, learners, and SCORM content.
  name: Geduk LMS API
  slug: geduk-lms-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/geduk-fr/plans/geduk-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geduk-fr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/geduk-fr/llms/geduk-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geduk-fr-llms.txt
- group: auth
  href: https://artifacts.apis.io/geduk-fr/well-known/geduk-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/geduk-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/geduk-fr/well-known/geduk-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geduk-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/geduk-fr/hosts/geduk-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geduk-fr-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://geduk.fr/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geduk.fr/en/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://geduk.fr/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://geduk.fr/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geduk.fr/
- group: auth
  href: https://artifacts.apis.io/geduk-fr/security/geduk-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geduk-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geduk-fr/security/geduk-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geduk-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geduk.fr/
coverage:
  checked: '2026-11-09'
  detail: Docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing all known hosts.
  evidence:
  - status: 200
    url: https://docs.geduk.fr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Geduk is a French SaaS learning management system (LMS) platform offering both cloud and dedicated hosting options. It supports SCORM, authoring tools, learner tracking, and virtual or in‑person sessions. Users can start for free without a credit card, with paid plans starting at €30 per month. The service is hosted in France, complies with local data regulations, and provides features like AI‑enhanced SCORM conversion, multilingual support, and integrations for digital certification. Geduk targets educational institutions and corporate training departments seeking a customizable, privacy‑focused LMS solution.
image: https://geduk.fr/assets/img/og-geduk.png
layout: provider
modified: '2026-11-09'
name: Geduk
nav: Providers
network: true
overview: 'Geduk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, LMS, French, and Training.


  Geduk''s developer surface includes pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Geduk Plans Pricing
  plan_count: 22
  slug: geduk-fr-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 18.4
      score: 22.6
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geduk-fr/geduk-fr-2026-12-08T211516.png
security:
- kind: domain-security
  name: Geduk Domain Security
  slug: geduk-fr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Geduk Vulnerability Disclosure
  slug: geduk-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: geduk-fr
tags:
- Education
- Software-as-a-Service
- LMS
- French
- Training
website: https://geduk.fr/
---
