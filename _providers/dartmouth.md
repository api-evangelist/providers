---
access_model:
  confidence: high
  label: Free · affiliation-gated except one keyless surface
  onboarding: unknown
  pricing: free
  public: false
  source:
  - probes
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Dartmouth''s institutional API platform, serving resource APIs such as People (directory identity) and Nextgen class schedules. Live and institution-operated: every resource path on api.dartmouth.edu r'
  name: DartAPI
  slug: dartapi
- description: 'An OpenAI- and Anthropic-compatible API over large language, embedding and reranking models running on Dartmouth''s own research-computing infrastructure, plus third-party cloud models the institution '
  name: Dartmouth Chat AI API
  slug: chat-ai
- description: Dartmouth's SAML identity provider, registered in the InCommon federation under entityID urn:mace:incommon:dartmouth.edu and retrievable as machine-readable metadata over the InCommon MDQ protocol. Th
  name: Dartmouth Identity Federation (InCommon)
  slug: identity-federation
- description: Dartmouth's open-data portal, a tenant site on Esri's ArcGIS Hub. The data and the catalog are Dartmouth's; the search API behind it is Esri's Hub Search API on the shared host hub.arcgis.com, which e
  name: Dartmouth Open Data (ArcGIS Hub tenant)
  slug: open-data
- description: Dartmouth's institutional repository for scholarly, research and educational output, running on bepress/Elsevier Digital Commons under a Dartmouth subdomain. Its OAI-PMH 2.0 endpoint is live and answe
  name: Dartmouth Digital Commons (bepress/Elsevier tenant)
  slug: digital-commons
- description: Dartmouth's research-data repository, a Dataverse 6.11 deployment on Dartmouth's own host. The native Dataverse API answers unauthenticated — /api/info/version returns 200 with the running version — b
  name: Dartmouth Dataverse
  slug: dataverse
- baseURL: https://courses.dartmouth.edu
  baseurl_source: declared
  description: Search and detail operations over the Dartmouth timetable of class meetings.
  name: Dartmouth College Class Search API
  slug: dartmouth-classsearch-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/dartmouth/capabilities/dartmouth-capability-edges.yml
  title: Dartmouth College Business Capability Map
  type: CapabilityMap
  url: capabilities/dartmouth-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://home.dartmouth.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dartmouth.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://courses.dartmouth.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Adartmouth.edu
- group: other
  title: ''
  type: OpenData
  url: https://data-dartmouth.opendata.arcgis.com/
- group: other
  title: ''
  type: ResearchRepository
  url: https://digitalcommons.dartmouth.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://rc.dartmouth.edu/
- group: build
  title: ''
  type: AITooling
  url: https://chat.dartmouth.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://policies.dartmouth.edu/policy/guidelines-using-generative-artificial-intelligence-genai-coursework
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.dartmouth.edu/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dartmouth
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dartmouth-dltg
- group: operate
  title: ''
  type: Support
  url: https://services.dartmouth.edu/TDClient/1806/Portal/Home/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.dartmouth.edu/privacy
- group: other
  title: ''
  type: SignIn
  url: https://login.dartmouth.edu/cas/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/dartmouth-college/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dartmouth
- group: company
  title: ''
  type: Blog
  url: https://home.dartmouth.edu/rss.xml
- group: design
  href: https://artifacts.apis.io/dartmouth/conformance/dartmouth-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dartmouth-education-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dartmouth/authentication/dartmouth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dartmouth-authentication.yml
- group: design
  href: https://artifacts.apis.io/dartmouth/errors/dartmouth-errors.yml
  title: ''
  type: Errors
  url: errors/dartmouth-errors.yml
- group: auth
  href: https://artifacts.apis.io/dartmouth/security/dartmouth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dartmouth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dartmouth/plans/dartmouth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dartmouth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dartmouth/rate-limits/dartmouth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dartmouth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dartmouth/finops/dartmouth-finops.yml
  title: ''
  type: FinOps
  url: finops/dartmouth-finops.yml
- group: other
  href: https://artifacts.apis.io/dartmouth/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/dartmouth/privacy/dartmouth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dartmouth-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/dartmouth/ai-preferences/dartmouth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dartmouth-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dartmouth/dartmouth-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dartmouth/desktop-ai-agent-workshop
coverage:
  detail: 'Dartmouth operates real APIs and almost all of them are closed. developer.dartmouth.edu, including every /docs/ page, 302s to Microsoft Entra SAML, so DartAPI''s endpoint inventory cannot be read from outside the institution and none is asserted here. api.dartmouth.edu answers 401 on every resource path and chat.dartmouth.edu/api answers 401 without a DARTMOUTH_API_KEY — both live, both credentialed, neither describable. What could be captured was captured: the keyless Dartmouth Class Search backend, described from live probes into a full artifact set, and Dartmouth''s InCommon SAML metadata. The research and data surfaces are tenant deployments whose contracts belong to Esri, bepress/Elsevier and the Dataverse project. Seven ArcGIS Hub Search OpenAPIs plus 26 files derived from them were removed from this repo on 2026-08-30; they described Esri''s product, were re-based onto chat.dartmouth.edu, and their sample data was a StoryMap about a park in Panama City.'
  evidence:
  - status: 200
    url: https://courses.dartmouth.edu/api/?page=fose&route=search
  - status: 401
    url: https://api.dartmouth.edu/api/people/
  - status: 405
    url: https://api.dartmouth.edu/api/jwt
  - status: 401
    url: https://chat.dartmouth.edu/api/models
  - status: 302
    url: https://developer.dartmouth.edu/docs/100_basic/010_introduction.md
  - status: 200
    url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Adartmouth.edu
  - status: 200
    url: https://digitalcommons.dartmouth.edu/do/oai/?verb=Identify
  - status: 200
    url: https://dataverse.dartmouth.edu/api/info/version
  - status: 503
    url: https://dataverse.dartmouth.edu/oai?verb=Identify
  - note: soft 404 — returns the Open WebUI SPA shell as text/html, not a specification
    status: 200
    url: https://chat.dartmouth.edu/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'Dartmouth College is a private Ivy League research university in Hanover, New Hampshire. Its programmable footprint is small, mostly gated, and largely operated by vendors on Dartmouth''s behalf — the ordinary shape for a research university, which is a federation of buyers rather than an API producer. Exactly one institution-operated interface is open to the public without credentials: the JSON backend of Dartmouth Class Search (courses.dartmouth.edu), which returns the full timetable of class meetings keyless and which Dartmouth does not document as an API. Everything else Dartmouth itself runs is behind authentication: DartAPI at api.dartmouth.edu answers 401 on every resource path and issues JWTs only against a hand-issued API key tied to a Dartmouth Service Account, its developer portal at developer.dartmouth.edu redirects to Microsoft Entra SAML so not one reference page is readable from outside, and the Dartmouth Chat AI API requires a DARTMOUTH_API_KEY. The one genuinely
  open machine-readable artifact Dartmouth publishes is its SAML identity-federation metadata in InCommon. The research and data surfaces — Dartmouth Open Data on ArcGIS Hub, Dartmouth Digital Commons on bepress/Elsevier, Dartmouth Dataverse — are Dartmouth''s data on someone else''s contract and are recorded here as tenant relationships, not as Dartmouth engineering.'
examples:
- key_count: 4
  name: Dartmouth College Class Search Example
  slug: dartmouth-class-search-example
finops:
- has_sources: true
  method: generated
  name: Dartmouth College Finops
  primary_unit: ''
  service_category: Education
  slug: dartmouth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dartmouth.png
json_schemas:
- name: Dartmouth Class Search response
  property_count: 3
  slug: dartmouth-class-search-response
layout: provider
modified: '2026-08-30'
name: Dartmouth College
nav: Providers
network: true
overview: 'Dartmouth College publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Class Search API, and 6 more. Tagged areas include University, Higher Education, Education, United States, and Ivy League.


  The Dartmouth College catalog on APIs.io includes 1 Spectral governance ruleset.


  Dartmouth College''s developer surface includes GitHub presence, support, engineering blog, authentication, and 27 more developer resources.'
plans:
- name: Dartmouth College Plans Pricing
  plan_count: 2
  slug: dartmouth-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Dartmouth College Rate Limits
  slug: dartmouth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 7
  extends: []
  name: Dartmouth College — class search rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: dartmouth-class-search-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 18.4
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 38.5
    catalog_earned_first_party: 0.0
    catalog_gap: 76.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 7.6
    contract_quality: 61.4
    developer_ergonomics: 50.5
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dartmouth/dartmouth-2026-07-25T211220.png
security:
- kind: authentication
  name: Dartmouth College Authentication
  slug: dartmouth-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Dartmouth College Domain Security
  slug: dartmouth-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: dartmouth
tags:
- University
- Higher Education
- Education
- United States
- Ivy League
- Private Research University
- Course Catalog
- Identity Federation
- Research Data
- Open Data
- Artificial Intelligence
website: https://home.dartmouth.edu/
---
