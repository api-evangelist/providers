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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Housing properties.
  name: One Degree Housing API
  slug: one-degree-housing-api
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Physical locations, phones, and schedules.
  name: One Degree Locations API
  slug: one-degree-locations-api
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Programs/services offered by organizations.
  name: One Degree Opportunities API
  slug: one-degree-opportunities-api
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Social-service organizations.
  name: One Degree Organizations API
  slug: one-degree-organizations-api
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Property types, rating types, and guides.
  name: One Degree Reference API
  slug: one-degree-reference-api
- baseURL: https://data.1degree.org/v1
  baseurl_source: declared
  description: Community submissions.
  name: One Degree Submissions API
  slug: one-degree-submissions-api
arazzos:
- description: Search opportunities by location, then load the top result's details and schedule.
  name: One Degree — find and detail a nearby service
  slug: one-degree-find-services
artifact_total: 19
collections:
- collection_type: postman
  name: One Degree
  slug: postman-one-degree
- collection_type: open
  name: One Degree Resource Server Housing API
  slug: open-one-degree-housing-api
- collection_type: open
  name: One Degree Resource Server Housing Locations API
  slug: open-one-degree-locations-api
- collection_type: open
  name: One Degree Resource Server Housing Opportunities API
  slug: open-one-degree-opportunities-api
- collection_type: open
  name: One Degree Resource Server Housing Organizations API
  slug: open-one-degree-organizations-api
- collection_type: open
  name: One Degree Resource Server Housing Reference API
  slug: open-one-degree-reference-api
- collection_type: open
  name: One Degree Resource Server Housing Submissions API
  slug: open-one-degree-submissions-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://about.1degree.org/feed/
- group: other
  href: https://artifacts.apis.io/one-degree/overlays/one-degree-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/one-degree-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://about.1degree.org/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/1deg/resource-server-api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/1deg/resource-server-api-docs/blob/main/README.md
- group: company
  title: ''
  type: Website
  url: https://www.1degree.org/
- group: company
  title: ''
  type: Blog
  url: https://about.1degree.org/latest-news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.1degree.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.1degree.org/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1deg
- group: operate
  title: ''
  type: Support
  url: https://about.1degree.org/contact-us/
- group: start
  title: ''
  type: SignUp
  url: http://socialservicedata.org/api/get-key/
- group: build
  href: https://artifacts.apis.io/one-degree/postman/one-degree.postman_collection.json
  title: ''
  type: Postman
  url: postman/one-degree.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/one-degree/authentication/one-degree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/one-degree-authentication.yml
- group: design
  href: https://artifacts.apis.io/one-degree/conventions/one-degree-conventions.yml
  title: ''
  type: Conventions
  url: conventions/one-degree-conventions.yml
- group: design
  href: https://artifacts.apis.io/one-degree/errors/one-degree-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/one-degree-problem-types.yml
- group: design
  href: https://artifacts.apis.io/one-degree/lifecycle/one-degree-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/one-degree-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/one-degree/conformance/one-degree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/one-degree-conformance.yml
- group: auth
  href: https://artifacts.apis.io/one-degree/security/one-degree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-degree-domain-security.yml
- group: design
  href: https://artifacts.apis.io/one-degree/data-model/one-degree-data-model.yml
  title: ''
  type: DataModel
  url: data-model/one-degree-data-model.yml
- group: agent
  href: https://artifacts.apis.io/one-degree/mcp/one-degree-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/one-degree-mcp.yml
- group: agent
  href: https://artifacts.apis.io/one-degree/llms/one-degree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-degree-llms.txt
- group: agent
  href: https://artifacts.apis.io/one-degree/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/one-degree/arazzo/one-degree-find-services.yml
  title: One Degree — find and detail a nearby service
  type: Arazzo
  url: arazzo/one-degree-find-services.yml
- group: commercial
  href: https://artifacts.apis.io/one-degree/terms/one-degree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/one-degree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/one-degree/privacy/one-degree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/one-degree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/one-degree/eligibility/one-degree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/one-degree-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/one-degree/ai-preferences/one-degree-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/one-degree-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/one-degree/data-license/one-degree-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/one-degree-data-license.yml
created: '2026-07-17'
description: One Degree is a California-based 501(c)(3) nonprofit technology organization that empowers low-income and underserved individuals, families, and social-service professionals to find and access life-changing benefits and services. Its Resource Server API exposes a curated, community- maintained database of social-service resources — organizations and the opportunities (programs and services) they offer, along with locations, phones, schedules, ratings, tags, comments, images, properties, guides, and housing properties. The API is designed for interoperability with third-party services so communities can coordinate and deliver social services more effectively. It is a read-focused REST API served at data.1degree.org/v1, authenticated with an api_key query parameter and HMAC-SHA256 request signatures for write verbs. Resource data is licensed under Creative Commons Attribution-NonCommercial 4.0 International.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/one-degree.png
layout: provider
modified: '2026-10-06'
name: One Degree
nav: Providers
network: true
overview: 'One Degree publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Housing API, Locations API, Opportunities API, and 3 more. Tagged areas include Company, Non-Profit, Social Services, Community Resources, and Human Services.


  The One Degree catalog on APIs.io includes 1 Spectral governance ruleset.


  One Degree''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 23 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: One Degree API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: one-degree-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.3
      score: 17.6
      weight: 0.15
    base: 39.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/one-degree/one-degree-2026-08-07T190242.png
security:
- kind: authentication
  name: One Degree Authentication
  slug: one-degree-authentication
  summary_line: apiKey/custom-signature · 2 schemes
- kind: domain-security
  name: One Degree Domain Security
  slug: one-degree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Explore a provider organization and its locations
  slug: one-degree-explore-organization
  url: https://artifacts.apis.io/one-degree/skills/one-degree-explore-organization.md
- name: Find social services near a location
  slug: one-degree-find-services-near-me
  url: https://artifacts.apis.io/one-degree/skills/one-degree-find-services-near-me.md
slug: one-degree
tags:
- Company
- Non-Profit
- Social Services
- Community Resources
- Human Services
- Public-benefit
- Housing
- Open Data
- Civic Tech
website: https://www.1degree.org/
---
