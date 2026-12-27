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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/demander-justice/security/demander-justice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demander-justice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.demanderjustice.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.demanderjustice.com/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.demanderjustice.com/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://www.demanderjustice.com/contacts/new
- group: other
  href: https://artifacts.apis.io/demander-justice/privacy/demander-justice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/demander-justice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/demander-justice/eligibility/demander-justice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/demander-justice-eligibility.yml
created: '2026-07-17'
description: Demander Justice (demanderjustice.com) is a French legal-technology company that lets everyday people (justiciables) resolve disputes and take a matter to court without hiring a lawyer. Through simplified, guided online procedures it helps users send formal notices (mise en demeure), file injonctions de payer, and bring cases before the relevant French courts across consumer, housing, telecom, travel, banking, neighbor, and small-claims disputes. The service combines legal information fiches with a step-by-step document-generation and court-filing workflow. Backed by Partech; profiled in the API Evangelist network under the Consumer sector. No public developer/API surface was found at enrichment time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/demander-justice.png
layout: provider
modified: '2026-07-18'
name: Demander Justice
nav: Providers
network: true
overview: 'Demander Justice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Legal, Legal Tech, and Justice.


  Demander Justice''s developer surface includes support and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/demander-justice/demander-justice-2026-07-25T211706.png
security:
- kind: domain-security
  name: Demander Justice Domain Security
  slug: demander-justice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: demander-justice
tags:
- Company
- Consumer
- Legal
- Legal Tech
- Justice
- Dispute Resolution
- France
- Access to Justice
website: https://www.demanderjustice.com/
---
