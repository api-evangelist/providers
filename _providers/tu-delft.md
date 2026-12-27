---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Delft University of Technology Agentic Access
  operation_count: 12
  slug: tu-delft-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: TU Delft's SimpleSAMLphp identity provider — the machine-readable half of NetID. It publishes a signed SAML 2.0 EntityDescriptor with an IDPSSODescriptor and is registered in SURFconext, the Dutch nat
  name: TU Delft SAML 2.0 Identity Provider (NetID)
  slug: identity-federation
- description: TU Delft runs an Elsevier Pure current research information system, exposed to the public as the research portal at research.tudelft.nl / pure.tudelft.nl and to integrators as the Pure Web Service und
  name: Elsevier Pure research portal (TU Delft tenancy)
  slug: pure
- baseURL: https://data.4tu.nl
  baseurl_source: declared
  description: Token-authenticated endpoints scoped to a depositor account.
  name: Delft University of Technology Account API
  phrasing_intents:
  - id: listAccountArticles
    intent: List my datasets
    question: Which datasets have I deposited?
  phrasing_ops: 1
  slug: tu-delft-account-api
- baseURL: https://data.4tu.nl
  baseurl_source: declared
  conformant_ops: 0
  description: Curated groupings of published datasets.
  name: Delft University of Technology Collections API
  phrasing_intents:
  - id: listCollections
    intent: List published collections
    question: Which published collections exist in the repository?
  - id: getCollection
    intent: Get a published collection
    question: How do I look up one published collection by its UUID?
  phrasing_ops: 2
  slug: tu-delft-collections-api
- baseURL: https://data.4tu.nl
  baseurl_source: declared
  conformant_ops: 4
  description: Published datasets (called "articles" on the Figshare-compatible v2 surface).
  name: Delft University of Technology Datasets API
  phrasing_intents:
  - id: listArticles
    intent: List published datasets (v2)
    question: What datasets are published on 4TU.ResearchData?
  - id: searchArticles
    intent: Search published datasets (v2)
    question: How do I search published datasets by keyword?
  - id: getArticle
    intent: Get one published dataset (v2)
    question: How do I look up a published dataset by its UUID?
  - id: listArticleFiles
    intent: List files in a dataset (v2)
    question: Which files are attached to a published dataset?
  - id: listArticleVersions
    intent: List published versions of a dataset (v2)
    question: What published versions exist for a dataset?
  - id: listDatasets
    intent: List published datasets (djehuty v3)
    question: How do I list published datasets with djehuty v3?
  phrasing_ops: 6
  slug: tu-delft-datasets-api
- baseURL: https://data.4tu.nl
  baseurl_source: declared
  conformant_ops: 1
  description: Controlled vocabularies — licenses, categories and depositing groups.
  name: Delft University of Technology Reference API
  phrasing_intents:
  - id: listLicenses
    intent: List licenses a depositor may apply
    question: Which licenses can a depositor choose when depositing a dataset?
  - id: listCategories
    intent: List subject categories for deposits
    question: What subject categories can I choose when depositing a dataset?
  - id: listGroups
    intent: List depositing institutions
    question: Which institutions can a dataset be associated with?
  phrasing_ops: 3
  slug: tu-delft-reference-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/tu-delft/agentic-access/tu-delft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tu-delft-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/rules/tu-delft-rules.yml
  title: ''
  type: Spectral
  url: rules/tu-delft-rules.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/rules/tu-delft-4tu-rules.yml
  title: ''
  type: Spectral
  url: rules/tu-delft-4tu-rules.yml
- group: agent
  href: https://artifacts.apis.io/tu-delft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/data-model/tu-delft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tu-delft-data-model.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/errors/tu-delft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tu-delft-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/tu-delft/well-known/tu-delft-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tu-delft-security.txt
- group: agent
  href: https://artifacts.apis.io/tu-delft/well-known/tu-delft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tu-delft-well-known.yml
- group: other
  href: https://artifacts.apis.io/tu-delft/hosts/tu-delft-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tu-delft-hosts.yml
- group: build
  href: https://artifacts.apis.io/tu-delft/integrations/tu-delft-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tu-delft-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tu-delft/vendors/tu-delft-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tu-delft-vendors.yml
- group: other
  href: https://artifacts.apis.io/tu-delft/capabilities/tu-delft-capability-edges.yml
  title: Delft University of Technology Business Capability Map
  type: X-CapabilityMap
  url: capabilities/tu-delft-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/4TUResearchData/djehuty/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/4TUResearchData/djehuty/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/4TUResearchData/djehuty/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/4TUResearchData/djehuty/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/4TUResearchData/djehuty/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://www.tudelft.nl/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tu-delft/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/4TUResearchData
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/4TUResearchData/djehuty
- group: docs
  title: ''
  type: Documentation
  url: https://djehuty.4tu.nl/
- group: docs
  title: ''
  type: APIReference
  url: https://djehuty.4tu.nl/
- group: other
  title: ''
  type: OpenData
  url: https://data.4tu.nl/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repository.tudelft.nl/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.tudelft.nl/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://tudelft.on.worldcat.org/discovery
- group: learn
  title: ''
  type: CourseCatalog
  url: https://studiegids.tudelft.nl/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.tudelft.nl/sso/saml2/idp/metadata.php
- group: other
  title: ''
  type: ResearchComputing
  url: https://doc.dhpc.tudelft.nl/delftblue/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.tudelft.nl/en/teaching-support/educational-advice/assess/guidelines/ai-chatbots-in-unsupervised-assessment
- group: build
  title: ''
  type: AITooling
  url: https://www.tudelft.nl/en/ai
- group: learn
  title: ''
  type: OpenCourseWare
  url: https://ocw.tudelft.nl/
- group: build
  title: ''
  type: Library
  url: https://www.tudelft.nl/en/library/
- group: company
  title: ''
  type: Blog
  url: https://community.data.4tu.nl/
- group: operate
  title: ''
  type: Support
  url: https://www.tudelft.nl/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tudelft.nl/en/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.4tu.nl/info/about-4turesearchdata/policies-guidelines
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.tudelft.nl/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/tu-delft/security/tu-delft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tu-delft-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tu-delft/security/tu-delft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tu-delft-domain-security.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/conformance/tu-delft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tu-delft-conformance.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/lifecycle/tu-delft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tu-delft-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/vocabulary/tu-delft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tu-delft-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tu-delft/json-ld/tu-delft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tu-delft-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tu-delft/plans/tu-delft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tu-delft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tu-delft/rate-limits/tu-delft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tu-delft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tu-delft/finops/tu-delft-finops.yml
  title: ''
  type: FinOps
  url: finops/tu-delft-finops.yml
- group: other
  href: https://artifacts.apis.io/tu-delft/review.yml
  title: ''
  type: Review
  url: review.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tudelft
- group: other
  href: https://artifacts.apis.io/tu-delft/privacy/tu-delft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tu-delft-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/tu-delft/data-license/tu-delft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tu-delft-data-license.yml
created: '2026-06-03'
description: 'Delft University of Technology (TU Delft) is the oldest and largest public technical university in the Netherlands and a member of the 4TU.Federation. Its programmable footprint is narrow, and this profile states that plainly rather than padding it. TU Delft operates exactly one public, unauthenticated API: the 4TU.ResearchData repository at data.4tu.nl, which runs on djehuty, open-source repository software written by 4TU.ResearchData and Nikhef. The /v2 surface is deliberately shape-compatible with the Figshare v2 API because that was a requirement of the 2023 migration OFF Figshare — the contract is not Figshare''s, and the service runs inside TU Delft''s own RIPE netblock (DUNET, 131.180.0.0/16). The other genuinely institution-operated machine-readable surface is a SAML 2.0 identity provider at login.tudelft.nl, published into the SURFconext national federation and onward to eduGAIN. Beyond those two, the picture is retirement and tenancy. The general-purpose institutional
  API platform at api.tudelft.nl — campus, buildings, courses, schedules, study results, organisation — no longer answers on port 80 or 443, and its documentation host apidoc.tudelft.nl has no DNS record at all. The research information portal at pure.tudelft.nl / research.tudelft.nl is an Elsevier Pure tenancy whose own API documentation canonicalises to api.elsevierpure.com: TU Delft''s data, Elsevier''s contract. The library discovery layer is an OCLC WorldCat tenancy. No working OAI-PMH endpoint exists on any TU Delft-operated host despite third-party registry entries claiming otherwise. TU Delft publishes no OpenAPI, no llms.txt, no scope vocabulary and no API changelog.'
examples:
- key_count: 5
  name: Delft University of Technology 4Tu Researchdata Examples
  slug: tu-delft-4tu-researchdata-examples
finops:
- has_sources: true
  method: generated
  name: Delft University of Technology Finops
  primary_unit: ''
  service_category: Education
  slug: tu-delft-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tu-delft.png
json_schemas:
- name: 4TU.ResearchData Dataset
  property_count: 42
  slug: tu-delft-4tu-dataset
jsonld:
- class_count: 16
  name: Tu Delft Context
  property_count: 0
  slug: tu-delft-context
layout: provider
modified: '2026-08-19'
name: Delft University of Technology
nav: Providers
network: true
overview: 'Delft University of Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Collections API, Datasets API, and 3 more. Tagged areas include University, Higher Education, Education, Technical University, and Research Data.


  The Delft University of Technology catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Delft University of Technology''s developer surface includes documentation, API reference, engineering blog, support, and 48 more developer resources.'
plans:
- name: Delft University of Technology Plans Pricing
  plan_count: 2
  slug: tu-delft-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Delft University of Technology Rate Limits
  slug: tu-delft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Delft University of Technology — 4tu rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 2
  slug: tu-delft-4tu-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Delft University of Technology API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: tu-delft-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 18.4
      score: 35.0
      weight: 0.15
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.94
  coverage:
    artifact_dirs: 37
    catalog_earned: 60.2
    catalog_earned_first_party: 0.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.6
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 66.5
    developer_ergonomics: 25.0
    discoverability: 76.8
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tu-delft/tu-delft-2026-10-11T194130.png
security:
- kind: authentication
  name: Delft University of Technology Authentication
  slug: tu-delft-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Delft University of Technology Domain Security
  slug: tu-delft-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Delft University of Technology Vulnerability Disclosure
  slug: tu-delft-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tu-delft-dataset-retrieval
  slug: tu-delft-dataset-retrieval
  url: https://artifacts.apis.io/tu-delft/skills/tu-delft-dataset-retrieval.md
slug: tu-delft
tags:
- University
- Higher Education
- Education
- Technical University
- Research Data
- Open Access
- Identity Federation
- Research Repository
- Research Computing
- 4TU.Federation
- Netherlands
- Europe
- Research
- Engineering
website: https://www.tudelft.nl/
---
