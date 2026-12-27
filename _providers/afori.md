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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.afori.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.afori.com/en/ressourcen/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afori.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afori.com/en/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://app.afori.com/
- group: agent
  href: https://artifacts.apis.io/afori/llms/afori-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afori-llms.txt
- group: agent
  href: https://artifacts.apis.io/afori/well-known/afori-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/afori-well-known.yml
- group: auth
  href: https://artifacts.apis.io/afori/security/afori-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/afori-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/afori/security/afori-trust-center.yml
  title: ''
  type: Compliance
  url: security/afori-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/afori/security/afori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afori-domain-security.yml
created: '2026-07-17'
description: Afori is a Barcelona- and Germany-based insurtech building an AI software platform designed specifically for insurance brokers (Versicherungsmakler). Its first product is an AI Sidebar that lives inside Microsoft Outlook and broker management systems (Maklerverwaltungsprogramme), turning unstructured emails and documents into structured, review-ready cases with tasks and reminders, context-aware email drafts, and prefilled claim notifications. Specialized AI agents (KI-Helfer) automate insurance-specific back-office work while keeping every action documented and auditable. The platform is EU-hosted, GDPR (DSGVO) compliant, ISO 27001:2022 certified, and built within the European regulatory framework (IDD, EU AI Act). Founded in 2025 by former wefox leaders Fabian Wesemann (CEO) and Sergi Banos (CTO), Afori raised a EUR 4M round led by General Catalyst. This API Evangelist profile was created as a portfolio-lead stub and enriched from Afori's public web surface; the company currently
  publishes no developer API, SDKs, or OpenAPI.
image: https://framerusercontent.com/assets/iSf0c4Oa5yzis5Qo4PsvxfXKbFM.png
layout: provider
modified: '2026-07-17'
name: Afori
nav: Providers
network: true
overview: 'Afori is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurtech, Insurance, and Artificial Intelligence.


  Afori''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 16.6
      score: 6.7
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afori/afori-2026-07-25T181742.png
security:
- kind: domain-security
  name: Afori Domain Security
  slug: afori-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Afori Trust Center
  slug: afori-trust-center
  summary_line: ISO 27001:2022
slug: afori
tags:
- Company
- Fintech
- Insurtech
- Insurance
- Artificial Intelligence
- AI Agents
- Brokerage
- Back Office Automation
- Germany
website: https://www.afori.com/en/
---
