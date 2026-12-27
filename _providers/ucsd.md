---
access_model:
  confidence: high
  label: Free · Campus affiliation required
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: University of California, San Diego Agentic Access
  operation_count: 28
  slug: ucsd-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 3
apis:
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Text completion endpoints on the UC San Diego TritonAI LLM gateway. Institution-operated on campus infrastructure; access requires an issued TritonAI API key.
  name: TritonAI Developer API — completions
  slug: tritonai-completions-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Embedding generation endpoints on the UC San Diego TritonAI LLM gateway. Institution-operated on campus infrastructure; access requires an issued TritonAI API key.
  name: TritonAI Developer API — embeddings
  slug: tritonai-embeddings-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Model discovery endpoints on the UC San Diego TritonAI LLM gateway. The catalogue of models the gateway exposes is published for campus users through the TritonAI Model Hub.
  name: TritonAI Developer API — models
  slug: tritonai-models-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Image generation endpoints on the UC San Diego TritonAI LLM gateway. Institution-operated on campus infrastructure; access requires an issued TritonAI API key.
  name: TritonAI Developer API — images
  slug: tritonai-images-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Speech synthesis and transcription endpoints on the UC San Diego TritonAI LLM gateway. Institution-operated on campus infrastructure; access requires an issued TritonAI API key.
  name: TritonAI Developer API — audio
  slug: tritonai-audio-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: SCIM 2.0 (RFC 7643 / RFC 7644) user and group provisioning surface exposed by the TritonAI gateway on UC San Diego infrastructure — 18 operations across /scim/v2/Users, /scim/v2/Groups, /scim/v2/Schem
  name: TritonAI Developer API — SCIM 2.0 provisioning
  slug: tritonai-scim-api
- description: The campus API gateway, running WSO2 API Manager 4.1.0 at api.ucsd.edu on UC San Diego address space (169.228.220.90), with a developer portal, a publisher console and a legacy carbon admin console. T
  name: UC San Diego API Gateway (WSO2 API Manager)
  slug: api-gateway
- description: UC San Diego's SAML 2.0 identity provider, "TritON", registered in the InCommon Federation under entityID urn:mace:incommon:ucsd.edu and distributed through the InCommon MDQ metadata service. The meta
  name: UC San Diego Shibboleth Identity Provider (InCommon / eduGAIN)
  slug: identity-federation
- description: The campus Web API Portal and REST API guidelines. TENANT, not institution-engineered — https://collab.ucsd.edu/api/api-documentation issues a 302 to https://ucsdcollab.atlassian.net/wiki and the cont
  name: UC San Diego Web API Portal (Atlassian Confluence Cloud tenant)
  slug: confluence-api-portal
- description: UC San Diego Library mints DOIs for its Digital Collections under DataCite repository account CDL.UCSD ("UC San Diego", registered 2012), prefix 10.6075. 22,934 DOIs resolve to library.ucsd.edu/dc lan
  name: UC San Diego DOI registration (DataCite / California Digital Library)
  slug: datacite-doi-registration
- baseURL: https://library.ucsd.edu
  baseurl_source: contract
  conformant_ops: 2
  description: Retrieval of a single digital object or assembled collection record.
  name: University of California, San Diego Objects API
  slug: ucsd-objects-api
- baseURL: https://library.ucsd.edu
  baseurl_source: contract
  conformant_ops: 1
  description: Faceted search across publicly discoverable digital objects and collections.
  name: University of California, San Diego Search API
  slug: ucsd-search-api
- baseURL: https://tritonai-api.ucsd.edu
  baseurl_source: declared
  description: Chat completion endpoints.
  name: University of California, San Diego Chat Completions API
  slug: ucsd-chat-completions-api
artifact_total: 35
collections:
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio API
  slug: open-ucsd-audio-api
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio chat API
  slug: open-ucsd-chat-api
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio completions API
  slug: open-ucsd-completions-api
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio embeddings API
  slug: open-ucsd-embeddings-api
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio images API
  slug: open-ucsd-images-api
- collection_type: open
  name: TritonAI Developer API (LiteLLM Gateway) audio models API
  slug: open-ucsd-models-api
common:
- group: other
  href: https://artifacts.apis.io/ucsd/capabilities/ucsd-capability-edges.yml
  title: University of California, San Diego Business Capability Map
  type: CapabilityMap
  url: capabilities/ucsd-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ucsd.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ucsd.edu/
- group: docs
  title: ''
  type: APIReference
  url: https://tritonai.ucsd.edu/developer-apis/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ucsd.edu/devportal
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aucsd.edu
- group: other
  title: ''
  type: ResearchRepository
  url: https://library.ucsd.edu/dc/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.ucsd.edu/dc/p/about
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.ucsd.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://datahub.ucsd.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://tritonai.ucsd.edu/about/trust-architecture.html
- group: build
  title: ''
  type: AITooling
  url: https://tritongpt.ucsd.edu/
- group: build
  title: ''
  type: AITooling
  url: https://tritonai.ucsd.edu/skills/index.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UCSD
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ucsdlib
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ucsd-ets
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ucsd.edu/about/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ucsd.edu/about/privacy.html
- group: operate
  title: ''
  type: Status
  url: https://status.ucsd.edu/
- group: operate
  title: ''
  type: Support
  url: https://support.ucsd.edu/services
- group: company
  title: ''
  type: Blog
  url: https://today.ucsd.edu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/uc-san-diego/
- group: agent
  href: https://artifacts.apis.io/ucsd/agentic-access/ucsd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ucsd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ucsd/security/ucsd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucsd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ucsd/authentication/ucsd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ucsd-authentication.yml
- group: design
  href: https://artifacts.apis.io/ucsd/conformance/ucsd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ucsd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ucsd/scopes/ucsd-scopes.yml
  title: ''
  type: Scopes
  url: scopes/ucsd-scopes.yml
- group: design
  href: https://artifacts.apis.io/ucsd/errors/ucsd-errors.yml
  title: ''
  type: Errors
  url: errors/ucsd-errors.yml
- group: design
  href: https://artifacts.apis.io/ucsd/lifecycle/ucsd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ucsd-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ucsd/plans/ucsd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ucsd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ucsd/rate-limits/ucsd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ucsd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ucsd/finops/ucsd-finops.yml
  title: ''
  type: FinOps
  url: finops/ucsd-finops.yml
- group: other
  href: https://artifacts.apis.io/ucsd/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/ucsd/terms/ucsd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ucsd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ucsd/privacy/ucsd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ucsd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ucsd/eligibility/ucsd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ucsd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ucsd/ai-preferences/ucsd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ucsd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ucsd/data-license/ucsd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ucsd-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ucsd/decorator-kit
created: '2026-06-03'
description: 'University of California, San Diego is a public research university in La Jolla, California, and a campus of the University of California system. Its programmable footprint is real but almost entirely inward-facing, and the honest summary is that UC San Diego operates infrastructure rather than publishing products. Four surfaces are genuinely institution-operated: TritonAI, an OpenAI-compatible LLM gateway running on the campus Data Science and Machine Learning Platform at tritonai-api.ucsd.edu, which publishes a live OpenAPI document and a SCIM 2.0 provisioning surface; a WSO2 API Manager 4.1.0 gateway at api.ucsd.edu whose catalogue is closed to anonymous clients; a Shibboleth identity provider registered in InCommon as urn:mace:incommon:ucsd.edu, whose SAML metadata is the one fully public machine-readable contract the institution has; and the Library Digital Collections, a locally developed Fedora/Solr repository that answers undocumented but live JSON at library.ucsd.edu/dc.
  What is NOT UC San Diego''s own engineering is the campus API portal — collab.ucsd.edu redirects to an Atlassian Confluence Cloud tenant — and the DOI registration behind the repository, which runs on a California Digital Library DataCite account. There is no open, self-service, externally documented API; every campus API requires a UC San Diego Single Sign-On account or an issued credential, and the institution says so plainly.'
examples:
- key_count: 3
  name: University of California, San Diego Chat Completion Example
  slug: ucsd-chat-completion-example
- key_count: 3
  name: University of California, San Diego Embeddings Example
  slug: ucsd-embeddings-example
- key_count: 3
  name: University of California, San Diego Library Dc Search Example
  slug: ucsd-library-dc-search-example
finops:
- has_sources: true
  method: generated
  name: University of California, San Diego Finops
  primary_unit: ''
  service_category: Education
  slug: ucsd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ucsd.png
json_schemas:
- name: TritonAI Chat Completion Request
  property_count: 7
  slug: ucsd-chat-completion-request
- name: TritonAI Embedding Request
  property_count: 3
  slug: ucsd-embedding-request
json_structures:
- name: University of California, San Diego Chat Completion Structure
  property_count: 7
  slug: ucsd-chat-completion-structure
- name: University of California, San Diego Embedding Structure
  property_count: 3
  slug: ucsd-embedding-structure
jsonld:
- class_count: 14
  name: Ucsd Context
  property_count: 3
  slug: ucsd-context
layout: provider
modified: '2026-08-19'
name: University of California, San Diego
nav: Providers
network: true
overview: 'University of California, San Diego publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including TritonAI Developer API — completions, TritonAI Developer API — embeddings, TritonAI Developer API — models, and 10 more. Tagged areas include Education, Higher Education, University, Public Research University, and UC System.


  The University of California, San Diego catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of California, San Diego''s developer surface includes documentation, API reference, GitHub presence, status page, support, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: University of California, San Diego Plans Pricing
  plan_count: 2
  slug: ucsd-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: University of California, San Diego Rate Limits
  slug: ucsd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of California, San Diego — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ucsd-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: University of California, San Diego API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 3
  slug: ucsd-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.4
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.86
  coverage:
    artifact_dirs: 33
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 65.8
    developer_ergonomics: 50.5
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ucsd/ucsd-2026-06-20T195946.png
security:
- kind: authentication
  name: University of California, San Diego Authentication
  slug: ucsd-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: University of California, San Diego Domain Security
  slug: ucsd-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ucsd
tags:
- Education
- Higher Education
- University
- Public Research University
- UC System
- United States
- California
- Research
- Research Data
- Digital Collections
- Identity Federation
- API Gateway
- Artificial Intelligence
- Research Computing
website: https://www.ucsd.edu/
---
