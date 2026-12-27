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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 4
  name: Shuffll Agentic Access
  operation_count: 106
  slug: shuffll-com-agentic-access
  summary_line: 106 operations · 47 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Inspect and administer permitted API access.
  name: Shuffll Access policies API
  slug: shuffll-com-access-policies-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Issue, inspect, rotate and revoke scoped credentials.
  name: Shuffll API keys API
  slug: shuffll-com-api-keys-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Browse owned assets and explicitly publish branding images.
  name: Shuffll Assets API
  slug: shuffll-com-assets-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Read and update workspace branding.
  name: Shuffll Branding API
  slug: shuffll-com-branding-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Create, configure and coordinate campaigns from published template versions. See each operation for rendering format and generation requirements.
  name: Shuffll Campaigns API
  slug: shuffll-com-campaigns-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Discover the operations available to the current principal.
  name: Shuffll Capabilities API
  slug: shuffll-com-capabilities-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Discover currently configured options available to your tenant.
  name: Shuffll Catalogs API
  slug: shuffll-com-catalogs-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Retrieve available options for AI voices, avatars, background music, and video category tags. Call these endpoints to populate field values when creating a project.
  name: Shuffll Configuration API
  slug: shuffll-com-configuration-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Monitor the automatic post-production enhancement process (branding, subtitles, audio cleanup) that runs after a project is created.
  name: Shuffll Enhance API
  slug: shuffll-com-enhance-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Trigger video export and retrieve the final downloadable video URLs.
  name: Shuffll Export API
  slug: shuffll-com-export-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Explicitly start video generation for selected recipients.
  name: Shuffll Generation API
  slug: shuffll-com-generation-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Invite accounts and manage pending invitations.
  name: Shuffll Invitations API
  slug: shuffll-com-invitations-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Inspect asynchronous operation status and results.
  name: Shuffll Jobs API
  slug: shuffll-com-jobs-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Manage workspace membership and roles.
  name: Shuffll Members API
  slug: shuffll-com-members-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Create and manage child workspaces within your tenant.
  name: Shuffll Organizations API
  slug: shuffll-com-organizations-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Provision partners and manage their account status.
  name: Shuffll Partners API
  slug: shuffll-com-partners-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Read and update campaign production settings.
  name: Shuffll Production settings API
  slug: shuffll-com-production-settings-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Create, monitor, and manage AI-generated video projects.
  name: Shuffll Projects API
  slug: shuffll-com-projects-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Manage campaign recipients without generating or sending videos.
  name: Shuffll Recipients API
  slug: shuffll-com-recipients-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Retrieve video results and campaign render analytics.
  name: Shuffll Results API
  slug: shuffll-com-results-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Discover published templates and their immutable versions.
  name: Shuffll Templates API
  slug: shuffll-com-templates-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Workspace-scoped transcription for the supported template callback integration.
  name: Shuffll Transcription API
  slug: shuffll-com-transcription-api
- baseURL: https://engage.shuffll.com/api
  baseurl_source: declared
  description: Create, finalize and revoke private image uploads.
  name: Shuffll Uploads API
  slug: shuffll-com-uploads-api
- baseURL: https://api.shuffll.com/api/v1
  baseurl_source: declared
  description: Manage workspaces within an organization, and list projects within a workspace.
  name: Shuffll Workspaces API
  slug: shuffll-com-workspaces-api
artifact_total: 35
asyncapis:
- description: ''
  name: Shuffll Com Webhooks
  slug: shuffll-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/shuffll-com/capabilities/shuffll-com-capability-edges.yml
  title: Shuffll Business Capability Map
  type: CapabilityMap
  url: capabilities/shuffll-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shuffll-com/agentic-access/shuffll-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shuffll-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/rules/shuffll-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shuffll-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/json-ld/shuffll-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shuffll-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shuffll-com/vocabulary/shuffll-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shuffll-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shuffll-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/asyncapi/shuffll-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shuffll-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/data-model/shuffll-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shuffll-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/conventions/shuffll-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shuffll-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/conventions/shuffll-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shuffll-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/errors/shuffll-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shuffll-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shuffll-com/conformance/shuffll-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shuffll-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shuffll-com/llms/shuffll-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shuffll-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shuffll-com/well-known/shuffll-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shuffll-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shuffll-com/hosts/shuffll-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shuffll-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shuffll-com/vendors/shuffll-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shuffll-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.shuffll.com/engage/quickstart
- group: auth
  href: https://artifacts.apis.io/shuffll-com/authentication/shuffll-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shuffll-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shuffll-com/security/shuffll-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shuffll-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shuffll.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shuffll.com/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.shuffll.com/engage
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shuffll.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shuffll.com/terms
- group: company
  title: ''
  type: Blog
  url: https://shuffll.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://shuffll.com/pricing
created: '2026-11-24'
description: Shuffll provides an AI‑powered video personalization platform that lets brands create, script, and render custom video content at scale. Through its Engage platform and public API, developers can programmatically generate personalized video stories, integrate with webhooks, and white‑label the experience on their own domains. Shuffll’s solution targets marketing, e‑commerce, and customer‑journey use cases, offering tools for campaign automation, workflow recipes, and real‑time personalization across channels.
image: https://shuffll.com/engage/og-engage-v1.png
jsonld:
- class_count: 65
  name: Shuffll Com Context
  property_count: 201
  slug: shuffll-com-context
layout: provider
modified: '2026-11-24'
name: Shuffll
nav: Providers
network: true
overview: 'Shuffll publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Access policies API, API keys API, Assets API, and 21 more. Tagged areas include Video, Personalization, Marketing, Artificial Intelligence, and Platform.


  The Shuffll catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shuffll''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 20 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Shuffll API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 17
  slug: shuffll-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 41.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Shuffll Authentication
  slug: shuffll-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Shuffll Domain Security
  slug: shuffll-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: shuffll-com-campaign-create-and-retrieve
  slug: shuffll-com-campaign-create-and-retrieve
  url: https://artifacts.apis.io/shuffll-com/skills/shuffll-com-campaign-create-and-retrieve.md
- name: shuffll-com-create-and-activate-partner
  slug: shuffll-com-create-and-activate-partner
  url: https://artifacts.apis.io/shuffll-com/skills/shuffll-com-create-and-activate-partner.md
- name: shuffll-com-create-project-and-check-status
  slug: shuffll-com-create-project-and-check-status
  url: https://artifacts.apis.io/shuffll-com/skills/shuffll-com-create-project-and-check-status.md
- name: shuffll-com-manage-organization-lifecycle
  slug: shuffll-com-manage-organization-lifecycle
  url: https://artifacts.apis.io/shuffll-com/skills/shuffll-com-manage-organization-lifecycle.md
- name: shuffll-com-upsert-recipients
  slug: shuffll-com-upsert-recipients
  url: https://artifacts.apis.io/shuffll-com/skills/shuffll-com-upsert-recipients.md
slug: shuffll-com
tags:
- Video
- Personalization
- Marketing
- Artificial Intelligence
- Platform
- Company
website: https://shuffll.com/
---
