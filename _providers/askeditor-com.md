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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AskEditor Agentic Access
  operation_count: 6
  slug: askeditor-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.askeditor.com
  baseurl_source: declared
  description: The Estimate API from AskEditor — 1 operation(s) for estimate.
  name: AskEditor Estimate API
  slug: askeditor-com-estimate-api
- baseURL: https://api.askeditor.com
  baseurl_source: declared
  description: The Recipes API from AskEditor — 1 operation(s) for recipes.
  name: AskEditor Recipes API
  slug: askeditor-com-recipes-api
- baseURL: https://api.askeditor.com
  baseurl_source: declared
  description: The Run API from AskEditor — 1 operation(s) for run.
  name: AskEditor Run API
  slug: askeditor-com-run-api
- baseURL: https://api.askeditor.com
  baseurl_source: declared
  description: The Uploads API from AskEditor — 3 operation(s) for uploads.
  name: AskEditor Uploads API
  slug: askeditor-com-uploads-api
artifact_total: 23
common:
- group: design
  href: https://artifacts.apis.io/askeditor-com/vocabulary/askeditor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askeditor-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/askeditor-com/data-model/askeditor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askeditor-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/askeditor-com/agentic-access/askeditor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askeditor-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/askeditor-com/plans/askeditor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askeditor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askeditor-com/rules/askeditor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/askeditor-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/askeditor-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/askeditor-com/changelog/askeditor-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askeditor-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/askeditor-com/authentication/askeditor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askeditor-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/askeditor-com/conformance/askeditor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askeditor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/askeditor-com/llms/askeditor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askeditor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/askeditor-com/hosts/askeditor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askeditor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/askeditor-com/vendors/askeditor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askeditor-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://askeditor.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.askeditor.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://askeditor.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AskEditor
- group: auth
  href: https://artifacts.apis.io/askeditor-com/security/askeditor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askeditor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askeditor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://askeditor.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://askeditor.com/docs/api-reference/overview.md
- group: commercial
  title: ''
  type: Pricing
  url: https://askeditor.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://askeditor.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askeditor.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askeditor.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://askeditor.com/docs/quickstart/rest.md
- group: operate
  title: ''
  type: Support
  url: https://askeditor.com/contact
- group: commercial
  href: https://artifacts.apis.io/askeditor-com/terms/askeditor-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askeditor-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askeditor-com/privacy/askeditor-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askeditor-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askeditor-com/eligibility/askeditor-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askeditor-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askeditor-com/ai-preferences/askeditor-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askeditor-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askeditor-com/data-license/askeditor-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askeditor-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/askeditor/ai-video-editing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/askeditor/video-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/askeditor/askeditor-plugin
created: '2026-11-02'
description: AskEditor is an AI video studio for founders, creators and small teams. Describe a video and an agent plans and makes it, or attach a clip you already shot and ask for the change you want; either way it lands on a real, frame-accurate timeline in your own brand, and posts to TikTok, Instagram, YouTube, X, LinkedIn and Facebook from the same place.
finops:
- has_sources: true
  method: derived
  name: AskEditor Finops
  primary_unit: ''
  service_category: ''
  slug: askeditor-com-finops
  template: true
image: https://askeditor.com/opengraph-image-1c1a04?37708fbb8cfb28e8
json_schemas:
- name: Estimate
  property_count: 0
  slug: askeditor-com-estimate
- name: GetV1RunRemoveBackgroundResponse
  property_count: 2
  slug: askeditor-com-get-v1-run-remove-background-response
- name: GetV1UploadsResponse
  property_count: 2
  slug: askeditor-com-get-v1-uploads-response
- name: GetV1UploadsTicketFileResponse
  property_count: 2
  slug: askeditor-com-get-v1-uploads-ticket-file-response
- name: PostV1RunIdResponse
  property_count: 4
  slug: askeditor-com-post-v1-run-id-response
- name: Template
  property_count: 0
  slug: askeditor-com-template
jsonld:
- class_count: 4
  name: Askeditor Com Context
  property_count: 6
  slug: askeditor-com-context
layout: provider
modified: '2026-11-02'
name: AskEditor
nav: Providers
network: true
overview: 'AskEditor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Estimate API, Recipes API, Run API, and 1 more. Tagged areas include Artificial Intelligence, Video Editing, Automation, and Productivity.


  The AskEditor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AskEditor''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, getting-started guide, and 27 more developer resources.'
plans:
- name: AskEditor Plans Pricing
  plan_count: 5
  slug: askeditor-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: AskEditor API Rules
  rule_count: 37
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 1
  slug: askeditor-com-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.33
  coverage:
    artifact_dirs: 44
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 44.4
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 20.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/askeditor-com/askeditor-com-2026-12-08T192952.png
security:
- kind: authentication
  name: AskEditor Authentication
  slug: askeditor-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AskEditor Domain Security
  slug: askeditor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: create-upload
  slug: askeditor-com-create-upload
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-create-upload.md
- name: create-video
  slug: askeditor-com-create-video
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-create-video.md
- name: estimate
  slug: askeditor-com-estimate
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-estimate.md
- name: get-upload
  slug: askeditor-com-get-upload
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-get-upload.md
- name: list-templates
  slug: askeditor-com-list-templates
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-list-templates.md
- name: upload-file
  slug: askeditor-com-upload-file
  url: https://artifacts.apis.io/askeditor-com/skills/askeditor-com-upload-file.md
slug: askeditor-com
tags:
- Artificial Intelligence
- Video Editing
- Automation
- Productivity
website: https://askeditor.com/
---
