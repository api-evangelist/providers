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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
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
- acting_count: 2
  human_in_the_loop: 0
  name: Orakl Agentic Access
  operation_count: 11
  slug: orakl-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: Resource 'CommonContent' operations.
  name: Orakl CommonContent API
  slug: orakl-commoncontent-api
- baseURL: /
  baseurl_source: spec
  description: CustomForms describe each node structure family, They are mandatory before creating any Node.
  name: Orakl CustomForm API
  slug: orakl-customform-api
- baseURL: /
  baseurl_source: spec
  description: Folders entity represent a directory on server with datetime and naming.
  name: Orakl Folder API
  slug: orakl-folder-api
- baseURL: /
  baseurl_source: spec
  description: The Login Check API from Orakl — 1 operation(s) for login check.
  name: Orakl Login Check API
  slug: orakl-login-check-api
- baseURL: /
  baseurl_source: spec
  description: NodesSources store Node content according to a translation and a NodeType.
  name: Orakl NodesSources API
  slug: orakl-nodessources-api
- baseURL: /
  baseurl_source: spec
  description: Page node-source entity.
  name: Orakl Page API
  slug: orakl-page-api
- baseURL: /
  baseurl_source: spec
  description: Tags are hierarchical entities used to qualify Nodes.
  name: Orakl Tag API
  slug: orakl-tag-api
- baseURL: /
  baseurl_source: spec
  description: Translations describe language locales to be used by Nodes, Tags, UrlAliases and Documents.
  name: Orakl Translation API
  slug: orakl-translation-api
- baseURL: /
  baseurl_source: spec
  description: Resource 'WebResponse' operations.
  name: Orakl WebResponse API
  slug: orakl-webresponse-api
artifact_total: 23
collections:
- collection_type: open
  name: Orakl Oncology public website CommonContent API
  slug: open-orakl-commoncontent-api
- collection_type: open
  name: Orakl Oncology public website CommonContent CustomForm API
  slug: open-orakl-customform-api
- collection_type: open
  name: Orakl Oncology public website CommonContent Folder API
  slug: open-orakl-folder-api
- collection_type: open
  name: Orakl Oncology public website CommonContent Login Check API
  slug: open-orakl-login-check-api
- collection_type: open
  name: Orakl Oncology public website CommonContent NodesSources API
  slug: open-orakl-nodessources-api
- collection_type: open
  name: Orakl Oncology public website CommonContent Page API
  slug: open-orakl-page-api
- collection_type: open
  name: Orakl Oncology public website CommonContent Tag API
  slug: open-orakl-tag-api
- collection_type: open
  name: Orakl Oncology public website CommonContent Translation API
  slug: open-orakl-translation-api
- collection_type: open
  name: Orakl Oncology public website CommonContent WebResponse API
  slug: open-orakl-webresponse-api
common:
- group: other
  href: https://artifacts.apis.io/orakl/overlays/orakl-website-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orakl-website-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/orakl/security/orakl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orakl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orakl-oncology.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.orakl-oncology.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.orakl-oncology.com/api/docs.jsonld
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orakl-oncology.com/legals
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orakl-oncology.com/legals
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orakloncology/
- group: agent
  href: https://artifacts.apis.io/orakl/agentic-access/orakl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orakl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orakl/authentication/orakl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orakl-authentication.yml
- group: agent
  href: https://artifacts.apis.io/orakl/well-known/orakl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orakl-well-known.yml
- group: agent
  href: https://artifacts.apis.io/orakl/mcp/orakl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/orakl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orakl/llms/orakl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orakl-llms.txt
- group: agent
  href: https://artifacts.apis.io/orakl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/orakl/terms/orakl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orakl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orakl/privacy/orakl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orakl-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/orakl/data-license/orakl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orakl-data-license.yml
created: '2026-07-17'
description: Orakl Oncology is a Paris-based TechBio company, a spin-off from the Gustave Roussy cancer institute, building an AI-powered drug-development platform that combines one of the largest biobanks of patient tumor avatars (organoids) with deep clinical and omics data and machine learning to predict how individual patients will respond to new cancer drug candidates. Its commercial products O-Predict and O-Validate deliver actionable response predictions to drug developers across clinical trials. This API Evangelist profile documents the public website API (an API Platform / Roadiz headless-CMS Hydra + JSON-LD surface with JWT authentication) that powers orakl-oncology.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orakl.png
layout: provider
modified: '2026-07-20'
name: Orakl
nav: Providers
network: true
overview: 'Orakl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including CommonContent API, CustomForm API, Folder API, and 6 more. Tagged areas include Company, TechBio, Oncology, Drug Development, and Artificial Intelligence.


  The Orakl catalog on APIs.io includes 1 Spectral governance ruleset.


  Orakl''s developer surface includes documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Orakl API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 7
  slug: orakl-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 25.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orakl/orakl-2026-08-07T190829.png
security:
- kind: authentication
  name: Orakl Authentication
  slug: orakl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orakl Domain Security
  slug: orakl-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Fetch Orakl Oncology website page content
  slug: orakl-fetch-page-content
  url: https://artifacts.apis.io/orakl/skills/orakl-fetch-page-content.md
slug: orakl
tags:
- Company
- TechBio
- Oncology
- Drug Development
- Artificial Intelligence
- Machine Learning
- Healthcare
- Biotechnology
- Precision Medicine
- Cancer Research
- Content Management
- JSON-LD
website: https://www.orakl-oncology.com/
---
