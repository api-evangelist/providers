---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 2
  name: Figshare Agentic Access
  operation_count: 157
  slug: figshare-agentic-access
  summary_line: 157 operations · 79 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  conformant_ops: 3
  description: The articles API from Figshare — 34 operation(s) for articles.
  name: Figshare Articles API
  slug: figshare-articles-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  description: The authors API from Figshare — 2 operation(s) for authors.
  name: Figshare Authors API
  slug: figshare-authors-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The collections API from Figshare — 21 operation(s) for collections.
  name: Figshare Collections API
  slug: figshare-collections-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  description: The institutions API from Figshare — 20 operation(s) for institutions.
  name: Figshare Institutions API
  slug: figshare-institutions-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  conformant_ops: 3
  description: The other API from Figshare — 7 operation(s) for other.
  name: Figshare Other API
  slug: figshare-other-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  description: The profiles API from Figshare — 2 operation(s) for profiles.
  name: Figshare Profiles API
  slug: figshare-profiles-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The projects API from Figshare — 17 operation(s) for projects.
  name: Figshare Projects API
  slug: figshare-projects-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  description: The symplectic API from Figshare — 5 operation(s) for symplectic.
  name: Figshare Symplectic API
  slug: figshare-symplectic-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  description: The oauth API from Figshare — 1 operation(s) for oauth.
  name: Figshare OAUTH API
  slug: figshare-oauth-api
- baseURL: https://api.figshare.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The altmetric API from Figshare, for altmetric.
  name: Figshare Altmetric API
  slug: figshare-altmetric-api
artifact_total: 64
collections:
- collection_type: postman
  name: Figshare altmetric API
  slug: postman-figshare-altmetric-api
- collection_type: postman
  name: Figshare altmetric articles API
  slug: postman-figshare-articles-api
- collection_type: postman
  name: Figshare altmetric authors API
  slug: postman-figshare-authors-api
- collection_type: postman
  name: Figshare altmetric collections API
  slug: postman-figshare-collections-api
- collection_type: postman
  name: Figshare altmetric institutions API
  slug: postman-figshare-institutions-api
- collection_type: postman
  name: Figshare altmetric oauth API
  slug: postman-figshare-oauth-api
- collection_type: postman
  name: Figshare altmetric other API
  slug: postman-figshare-other-api
- collection_type: postman
  name: Figshare altmetric profiles API
  slug: postman-figshare-profiles-api
- collection_type: postman
  name: Figshare altmetric projects API
  slug: postman-figshare-projects-api
- collection_type: postman
  name: Figshare altmetric symplectic API
  slug: postman-figshare-symplectic-api
- collection_type: open
  name: Figshare altmetric API
  slug: open-figshare-altmetric-api
- collection_type: open
  name: Figshare altmetric articles API
  slug: open-figshare-articles-api
- collection_type: open
  name: Figshare altmetric authors API
  slug: open-figshare-authors-api
- collection_type: open
  name: Figshare altmetric collections API
  slug: open-figshare-collections-api
- collection_type: open
  name: Figshare altmetric institutions API
  slug: open-figshare-institutions-api
- collection_type: open
  name: Figshare altmetric oauth API
  slug: open-figshare-oauth-api
- collection_type: open
  name: Figshare altmetric other API
  slug: open-figshare-other-api
- collection_type: open
  name: Figshare altmetric profiles API
  slug: open-figshare-profiles-api
- collection_type: open
  name: Figshare altmetric projects API
  slug: open-figshare-projects-api
- collection_type: open
  name: Figshare altmetric symplectic API
  slug: open-figshare-symplectic-api
common:
- group: design
  href: https://artifacts.apis.io/figshare/rules/figshare-rules.yml
  title: ''
  type: Spectral
  url: rules/figshare-rules.yml
- group: design
  href: https://artifacts.apis.io/figshare/rules/figshare-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/figshare-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/figshare/json-ld/figshare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/figshare-context.jsonld
- group: agent
  href: https://artifacts.apis.io/figshare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/figshare/data-model/figshare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/figshare-data-model.yml
- group: design
  href: https://artifacts.apis.io/figshare/errors/figshare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/figshare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/figshare/conformance/figshare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figshare-conformance.yml
- group: other
  href: https://artifacts.apis.io/figshare/overlays/figshare-oauth-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/figshare-oauth-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/figshare/hosts/figshare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/figshare-hosts.yml
- group: build
  href: https://artifacts.apis.io/figshare/integrations/figshare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/figshare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/figshare/vendors/figshare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/figshare-vendors.yml
- group: build
  href: https://artifacts.apis.io/figshare/packages/figshare-packages.yml
  title: ''
  type: SDKs
  url: packages/figshare-packages.yml
- group: build
  href: https://artifacts.apis.io/figshare/packages/figshare-packages.yml
  title: ''
  type: Packages
  url: packages/figshare-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.figshare.com/v2/
- group: other
  href: https://artifacts.apis.io/figshare/capabilities/figshare-capability-edges.yml
  title: Figshare Business Capability Map
  type: CapabilityMap
  url: capabilities/figshare-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/figshare/overview
- group: agent
  href: https://artifacts.apis.io/figshare/agentic-access/figshare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/figshare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/figshare/security/figshare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figshare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/figshare/authentication/figshare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figshare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/figshare/scopes/figshare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/figshare-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://figshare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.figshare.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/figshare
- group: company
  title: ''
  type: Blog
  url: https://info.figshare.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://info.figshare.com/figshare-plus/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.figshare.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/figshare/
- group: other
  title: ''
  type: X
  url: https://x.com/figshare
- group: operate
  title: ''
  type: Support
  url: https://support.figshare.com/
- group: docs
  title: ''
  type: UserDocumentation
  url: https://info.figshare.com/user-guide/how-to-use-the-figshare-api/
- group: commercial
  href: https://artifacts.apis.io/figshare/plans/figshare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/figshare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/figshare/rate-limits/figshare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/figshare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/figshare/finops/figshare-finops.yml
  title: ''
  type: FinOps
  url: finops/figshare-finops.yml
- group: design
  href: https://artifacts.apis.io/figshare/vocabulary/figshare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/figshare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/figshare/json-ld/figshare-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/figshare-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://info.figshare.com/blog/feed/
created: '2026-06-12'
description: Figshare is a research data repository platform that enables researchers, institutions, and organizations to upload, manage, and publicly share scientific outputs including datasets, figures, media, papers, posters, and software. The platform provides persistent DOI assignment for all published research outputs, enabling proper citation and long-term discoverability. Figshare's REST API v2 allows programmatic access to articles, collections, projects, file uploads, statistics, and administrative functions. The platform is built on AWS infrastructure and supports both individual researchers with a free 20GB tier and institutional deployments with custom storage configurations up to multiple terabytes.
examples:
- key_count: 17
  name: Figshare Article Example
  slug: figshare-article-example
- key_count: 10
  name: Figshare Collection Example
  slug: figshare-collection-example
- key_count: 11
  name: Figshare File_Upload Example
  slug: figshare-file_upload-example
- key_count: 9
  name: Figshare Project Example
  slug: figshare-project-example
finops:
- has_sources: false
  method: generated
  name: Figshare Finops
  primary_unit: ''
  service_category: ''
  slug: figshare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/figshare.png
json_schemas:
- name: Account
  property_count: 19
  slug: figshare-account
- name: AltmetricInstitution
  property_count: 3
  slug: figshare-altmetric-institution
- name: Article
  property_count: 16
  slug: figshare-article
- name: ArticleComplete
  property_count: 7
  slug: figshare-articlecomplete
- name: Author
  property_count: 7
  slug: figshare-author
- name: Category
  property_count: 6
  slug: figshare-category
- name: Collection
  property_count: 6
  slug: figshare-collection
- name: CollectionComplete
  property_count: 23
  slug: figshare-collectioncomplete
- name: CreateOAuthToken
  property_count: 7
  slug: figshare-create-oauth-token
- name: FundingInformation
  property_count: 6
  slug: figshare-fundinginformation
- name: License
  property_count: 3
  slug: figshare-license
- name: OAuthToken
  property_count: 6
  slug: figshare-oauth-token
- name: PrivateFile
  property_count: 5
  slug: figshare-privatefile
- name: ProfileUpdateData
  property_count: 12
  slug: figshare-profile-update-data
- name: Project
  property_count: 5
  slug: figshare-project
- name: ProjectComplete
  property_count: 7
  slug: figshare-projectcomplete
- name: PublicFile
  property_count: 8
  slug: figshare-publicfile
jsonld:
- class_count: 38
  name: Figshare Context
  property_count: 5
  slug: figshare-context
layout: provider
modified: '2026-06-12'
name: Figshare
nav: Providers
network: true
overview: 'Figshare publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Articles API, Authors API, Collections API, and 7 more. Tagged areas include Research Data, Research Repository, Open Science, DOI, and Datasets.


  The Figshare catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Figshare''s developer surface includes API reference, authentication, documentation, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: Figshare Plans Pricing
  plan_count: 8
  slug: figshare-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Figshare Rate Limits
  slug: figshare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Figshare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: figshare-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Figshare API Rules
  rule_count: 70
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 17
  slug: figshare-rules
scopes:
- name: Figshare Scopes
  scope_count: 1
  slug: figshare-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 33.1
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/figshare/figshare-2026-06-20T181159.png
security:
- kind: authentication
  name: Figshare Authentication
  slug: figshare-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Figshare Domain Security
  slug: figshare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: figshare-authors-search-and-details
  slug: figshare-authors-search-and-details
  url: https://artifacts.apis.io/figshare/skills/figshare-authors-search-and-details.md
- name: figshare-create-and-publish-article
  slug: figshare-create-and-publish-article
  url: https://artifacts.apis.io/figshare/skills/figshare-create-and-publish-article.md
- name: figshare-create-project-with-article
  slug: figshare-create-project-with-article
  url: https://artifacts.apis.io/figshare/skills/figshare-create-project-with-article.md
slug: figshare
tags:
- Research Data
- Research Repository
- Open Science
- DOI
- Datasets
- Academic
- File Storage
- Open Access
- Figshare
- OAI-PMH
website: https://figshare.com/
---
