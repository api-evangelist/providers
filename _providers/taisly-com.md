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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Taisly Agentic Access
  operation_count: 11
  slug: taisly-com-agentic-access
  summary_line: 11 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.taisly.com/api/private
  baseurl_source: declared
  description: Generate, view, and revoke API keys for authentication. API keys are available on every plan. Usage limits depend on the plan.
  name: Taisly API Key Management API
  slug: taisly-com-api-key-management-api
- baseURL: https://app.taisly.com/api/private
  baseurl_source: declared
  description: View connected social media accounts.
  name: Taisly Platforms API
  slug: taisly-com-platforms-api
- baseURL: https://app.taisly.com/api/private
  baseurl_source: declared
  description: Upload videos and post to multiple platforms simultaneously. Schedule posts for later or post immediately.
  name: Taisly Posts API
  slug: taisly-com-posts-api
- baseURL: https://app.taisly.com/api/private
  baseurl_source: declared
  description: Configure automatic reposting rules to share content from one platform to others automatically.
  name: Taisly Reposts API
  slug: taisly-com-reposts-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/taisly-com/capabilities/taisly-com-capability-edges.yml
  title: Taisly Business Capability Map
  type: CapabilityMap
  url: capabilities/taisly-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taisly-com/agentic-access/taisly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taisly-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taisly-com/rules/taisly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taisly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taisly-com/json-ld/taisly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taisly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taisly-com/vocabulary/taisly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taisly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taisly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taisly-com/data-model/taisly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taisly-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/taisly-com/cli/taisly-com-cli.yml
  title: ''
  type: CLI
  url: cli/taisly-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/taisly-com/authentication/taisly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taisly-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/taisly-com/errors/taisly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taisly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taisly-com/conformance/taisly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taisly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taisly-com/llms/taisly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taisly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/taisly-com/well-known/taisly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taisly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taisly-com/hosts/taisly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taisly-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taisly
- group: auth
  href: https://artifacts.apis.io/taisly-com/security/taisly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taisly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taisly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taisly.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.taisly.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.taisly.com/en/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://taisly.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taisly.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taisly.com/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://taisly.com/
created: '2026-11-26'
description: Taisly provides an automated video posting and reposting platform that lets users share short-form videos across multiple social media channels such as TikTok, Instagram Reels, YouTube Shorts, Snapchat, and more. The service includes scheduling, AI‑powered agents for content creation, and a RESTful API (MCP) for developers to integrate posting, account management, and analytics into their own applications. Taisly aims to simplify social media marketing for creators, influencers, brands, and agencies by handling cross‑platform distribution, compliance, and performance tracking.
image: https://taisly.com/meta.png
json_schemas:
- name: PostSettings
  property_count: 2
  slug: taisly-com-post-settings
jsonld:
- class_count: 1
  name: Taisly Com Context
  property_count: 2
  slug: taisly-com-context
layout: provider
modified: '2026-11-26'
name: Taisly
nav: Providers
network: true
overview: 'Taisly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including API Key Management API, Platforms API, Posts API, and 1 more. Tagged areas include Video Posting, Social Media, Automation, and Scheduling.


  The Taisly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taisly''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Taisly API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: taisly-com-rules
score:
  band: developing
  composite: 42.5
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
    base: 42.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
  name: Taisly Authentication
  slug: taisly-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Taisly Domain Security
  slug: taisly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: taisly-com-manage-repost-configurations
  slug: taisly-com-manage-repost-configurations
  url: https://artifacts.apis.io/taisly-com/skills/taisly-com-manage-repost-configurations.md
- name: taisly-com-rotate-api-key
  slug: taisly-com-rotate-api-key
  url: https://artifacts.apis.io/taisly-com/skills/taisly-com-rotate-api-key.md
slug: taisly-com
tags:
- Video Posting
- Social Media
- Automation
- Scheduling
website: https://taisly.com/
---
