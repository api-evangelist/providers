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
api_count: 1
apis:
- description: Partner API offered to study-abroad agencies, schools, universities and companies under the Uniplaces B2B partnership programme, used to import a selection of Uniplaces accommodation and offer it unde
  name: Uniplaces B2B Open API
  slug: uniplaces-b2b-open-api
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.uniplaces.com/
- group: agent
  href: https://artifacts.apis.io/uniplaces/llms/uniplaces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniplaces-llms.txt
- group: other
  href: https://artifacts.apis.io/uniplaces/hosts/uniplaces-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniplaces-hosts.yml
- group: build
  href: https://artifacts.apis.io/uniplaces/integrations/uniplaces-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uniplaces-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/uniplaces/security/uniplaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniplaces-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uniplaces.com/
- group: operate
  title: ''
  type: Support
  url: https://www.uniplaces.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.uniplaces.com/city-explorer/
- group: start
  title: ''
  type: Login
  url: https://www.uniplaces.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.uniplaces.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uniplaces.com/terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniplaces.com/terms/privacy-policy
- group: other
  title: ''
  type: AffiliateProgram
  url: https://partnerships.uniplaces.com/affiliates/
- group: company
  title: ''
  type: Partners
  url: https://www.uniplaces.com/partners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uniplaces
- group: company
  title: ''
  type: About
  url: https://www.uniplaces.com/about-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.uniplaces.com/terms/privacy-policy
created: '2026-12-24'
description: Uniplaces is a London-headquartered online marketplace for mid- and long-term accommodation for students and young professionals, connecting tenants with landlords and property managers across major European cities with verified listings, online booking and payment, and booking protection. Operated by Uniplaces Limited (registered in England and Wales, 08674633), it also runs an affiliate programme for creators and publishers and B2B partnerships for study-abroad agencies, universities and companies, including an Open API that lets partners import a selection of Uniplaces accommodation under their own brand after a contact request.
image: https://static-spa-homepage.uniplaces.com/static/images/uniplaces-logo-small.png
layout: provider
modified: '2026-12-24'
name: Uniplaces
nav: Providers
network: true
overview: 'Uniplaces is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accommodation, Student Housing, Real Estate, and Rentals.


  Uniplaces'' developer surface includes documentation, support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uniplaces Domain Security
  slug: uniplaces-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uniplaces
tags:
- Company
- Accommodation
- Student Housing
- Real Estate
- Rentals
- Marketplace
- Travel
- Affiliate Program
website: https://www.uniplaces.com/
---
