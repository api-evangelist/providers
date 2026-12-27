---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: VirtuousAI Agentic Access
  operation_count: 2
  slug: virtuousai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://data.virtuousai.com
  baseurl_source: declared
  description: The Data API from VirtuousAI, for data.
  name: VirtuousAI Data API
  slug: virtuousai-data-api
- baseURL: https://data.virtuousai.com
  baseurl_source: declared
  description: The Data Upload Api API from VirtuousAI, for data upload api.
  name: VirtuousAI Data Upload API
  slug: virtuousai-data-upload-api-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/virtuousai/agentic-access/virtuousai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/virtuousai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/rules/virtuousai-rules.yml
  title: ''
  type: Spectral
  url: rules/virtuousai-rules.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/json-ld/virtuousai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/virtuousai-context.jsonld
- group: design
  href: https://artifacts.apis.io/virtuousai/vocabulary/virtuousai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/virtuousai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/virtuousai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/data-model/virtuousai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virtuousai-data-model.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/conventions/virtuousai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virtuousai-conventions.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/errors/virtuousai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virtuousai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virtuousai/conformance/virtuousai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virtuousai-conformance.yml
- group: other
  href: https://artifacts.apis.io/virtuousai/overlays/virtuousai-data-upload-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtuousai-data-upload-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/virtuousai/a2a/virtuousai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/virtuousai-a2a.yml
- group: other
  href: https://artifacts.apis.io/virtuousai/hosts/virtuousai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/virtuousai-hosts.yml
- group: other
  href: https://artifacts.apis.io/virtuousai/vendors/virtuousai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/virtuousai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vanta.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VirtuousAI
- group: auth
  href: https://artifacts.apis.io/virtuousai/security/virtuousai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtuousai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.virtuousai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.virtuousai.com/blog
- group: company
  title: ''
  type: About
  url: https://www.virtuousai.com/company
- group: operate
  title: ''
  type: Contact
  url: https://www.virtuousai.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.virtuousai.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtuousai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtuousai.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/virtuousai.com/trust/y3ith25hyvezjnbu9mil2x
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/virtuousai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VirtuousAI_official
created: '2026-12-24'
description: VirtuousAI builds VirtuOS, an AI operating system for mid-market businesses that connects a company's data, teams, systems and goals into a shared "connected intelligence" layer it describes as a corporate brain. Its BAIO platform targets retail and real estate organizations, aligning strategy and execution across siloed systems. The company also appears on the Nasdaq Private Market secondary venue. No public developer API, documentation or developer portal was found on its website.
image: https://cdn.prod.website-files.com/696952796e720f13ece4ec25/696952796e720f13ece4ee4b_833b8ad60d0659adaa52838ba57fb8cc_VAI_VirtuBlog_OpenGraph_thumbnail.png
json_schemas:
- name: Body_upload_data_data_upload_data_post
  property_count: 3
  slug: virtuousai-body-upload-data-data-upload-data-post
jsonld:
- class_count: 3
  name: Virtuousai Context
  property_count: 7
  slug: virtuousai-context
layout: provider
modified: '2026-12-24'
name: VirtuousAI
nav: Providers
network: true
overview: 'VirtuousAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Data API and Data Upload API. Tagged areas include Company, Artificial Intelligence, AI Operating System, Enterprise Software, and Business Intelligence.


  The VirtuousAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VirtuousAI''s developer surface includes getting-started guide, documentation, engineering blog, FAQ, YouTube channel, and 22 more developer resources.'
plans:
- name: VirtuousAI Plans Pricing
  plan_count: 0
  slug: virtuousai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: VirtuousAI Rate Limits
  slug: virtuousai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: VirtuousAI API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: virtuousai-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 44.4
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VirtuousAI Authentication
  slug: virtuousai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: VirtuousAI Domain Security
  slug: virtuousai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: virtuousai-upload-data
  slug: virtuousai-upload-data
  url: https://artifacts.apis.io/virtuousai/skills/virtuousai-upload-data.md
slug: virtuousai
tags:
- Company
- Artificial Intelligence
- AI Operating System
- Enterprise Software
- Business Intelligence
- Retail
- Real Estate
website: https://www.virtuousai.com/
---
