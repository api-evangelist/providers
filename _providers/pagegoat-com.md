---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 3
  name: PageGoat Agentic Access
  operation_count: 51
  slug: pagegoat-com-agentic-access
  summary_line: 51 operations · 29 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The free-link-claim-controller API from PageGoat — 1 operation(s) for free-link-claim-controller.
  name: PageGoat Free Link Claim Controller API
  slug: pagegoat-com-free-link-claim-controller-api
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The me-controller API from PageGoat — 2 operation(s) for me-controller.
  name: PageGoat Me Controller API
  slug: pagegoat-com-me-controller-api
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The project-controller API from PageGoat — 4 operation(s) for project-controller.
  name: PageGoat Project Controller API
  slug: pagegoat-com-project-controller-api
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The site-controller API from PageGoat — 25 operation(s) for site-controller.
  name: PageGoat Site Controller API
  slug: pagegoat-com-site-controller-api
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The usage-controller API from PageGoat — 1 operation(s) for usage-controller.
  name: PageGoat Usage Controller API
  slug: pagegoat-com-usage-controller-api
- baseURL: https://api.pagegoat.com
  baseurl_source: declared
  description: The workspace-controller API from PageGoat — 5 operation(s) for workspace-controller.
  name: PageGoat Workspace Controller API
  slug: pagegoat-com-workspace-controller-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/pagegoat-com/agentic-access/pagegoat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagegoat-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pagegoat-com/plans/pagegoat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagegoat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagegoat-com/rules/pagegoat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pagegoat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pagegoat-com/json-ld/pagegoat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagegoat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagegoat-com/vocabulary/pagegoat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagegoat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagegoat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagegoat-com/data-model/pagegoat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagegoat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagegoat-com/errors/pagegoat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagegoat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagegoat-com/conformance/pagegoat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagegoat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagegoat-com/llms/pagegoat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagegoat-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagegoat-com/well-known/pagegoat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagegoat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagegoat-com/hosts/pagegoat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagegoat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagegoat-com/vendors/pagegoat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagegoat-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagegoat.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pagegoat.com/
- group: start
  title: ''
  type: Sandbox
  url: https://pagegoat.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagegoat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pagegoat.com/plans
- group: start
  title: ''
  type: Login
  url: https://pagegoat.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://pagegoat.com/docs
- group: auth
  href: https://artifacts.apis.io/pagegoat-com/authentication/pagegoat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagegoat-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pagegoat-com/security/pagegoat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagegoat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagegoat.com/
created: '2026-11-20'
description: PageGoat provides a service that converts HTML, PDF, Markdown, or plain text files into shareable links. Users can upload files for free for up to four hours without an account, or subscribe for continued access starting at $2.99 per month. The platform emphasizes simplicity and quick sharing, targeting developers and content creators needing temporary hosting solutions.
image: https://pagegoat.com/opengraph-image?9fc71993226dfd77
json_schemas:
- name: Comment
  property_count: 11
  slug: pagegoat-com-comment
- name: SetVisibilityRequest
  property_count: 6
  slug: pagegoat-com-set-visibility-request
- name: Site
  property_count: 25
  slug: pagegoat-com-site
- name: UploadSiteForm
  property_count: 5
  slug: pagegoat-com-upload-site-form
- name: Usage
  property_count: 7
  slug: pagegoat-com-usage
- name: VisitorPage
  property_count: 8
  slug: pagegoat-com-visitor-page
jsonld:
- class_count: 44
  name: Pagegoat Com Context
  property_count: 99
  slug: pagegoat-com-context
layout: provider
modified: '2026-11-20'
name: PageGoat
nav: Providers
network: true
overview: 'PageGoat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Free Link Claim Controller API, Me Controller API, Project Controller API, and 3 more. Tagged areas include File Sharing, Link Generation, Content Hosting, Developer Tools, and Software-as-a-Service.


  The PageGoat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PageGoat''s developer surface includes sandbox, pricing, documentation, authentication, and 19 more developer resources.'
plans:
- name: PageGoat Plans Pricing
  plan_count: 3
  slug: pagegoat-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: PageGoat API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 7
  slug: pagegoat-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PageGoat Authentication
  slug: pagegoat-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PageGoat Domain Security
  slug: pagegoat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: pagegoat-com-create-and-get-project
  slug: pagegoat-com-create-and-get-project
  url: https://artifacts.apis.io/pagegoat-com/skills/pagegoat-com-create-and-get-project.md
- name: pagegoat-com-manage-visitors
  slug: pagegoat-com-manage-visitors
  url: https://artifacts.apis.io/pagegoat-com/skills/pagegoat-com-manage-visitors.md
- name: pagegoat-com-manage-workspace-members
  slug: pagegoat-com-manage-workspace-members
  url: https://artifacts.apis.io/pagegoat-com/skills/pagegoat-com-manage-workspace-members.md
slug: pagegoat-com
tags:
- File Sharing
- Link Generation
- Content Hosting
- Developer Tools
- Software-as-a-Service
website: https://pagegoat.com/
---
