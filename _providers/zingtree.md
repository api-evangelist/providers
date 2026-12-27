---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://zingtree.com/api/v1
  baseurl_source: declared
  description: RESTful API that returns JSON. You can use it to search workflows (trees) by tag, retrieve session data, transcripts, notes and form data, read the event log, list sessions per tree or agent, add, tag
  name: Zingtree REST API
  slug: zingtree-rest-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/zingtree/rate-limits/zingtree-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zingtree-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zingtree/rules/zingtree-rules.yml
  title: ''
  type: Spectral
  url: rules/zingtree-rules.yml
- group: design
  href: https://artifacts.apis.io/zingtree/json-ld/zingtree-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zingtree-context.jsonld
- group: design
  href: https://artifacts.apis.io/zingtree/vocabulary/zingtree-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zingtree-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zingtree/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zingtree/data-model/zingtree-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zingtree-data-model.yml
- group: design
  href: https://artifacts.apis.io/zingtree/components/zingtree-components.yml
  title: ''
  type: Components
  url: components/zingtree-components.yml
- group: build
  href: https://artifacts.apis.io/zingtree/cli/zingtree-cli.yml
  title: ''
  type: CLI
  url: cli/zingtree-cli.yml
- group: design
  href: https://artifacts.apis.io/zingtree/conventions/zingtree-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zingtree-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zingtree.com/
- group: auth
  href: https://artifacts.apis.io/zingtree/authentication/zingtree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zingtree-authentication.yml
- group: design
  href: https://artifacts.apis.io/zingtree/lifecycle/zingtree-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zingtree-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zingtree/errors/zingtree-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zingtree-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zingtree/conformance/zingtree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zingtree-conformance.yml
- group: other
  href: https://artifacts.apis.io/zingtree/overlays/zingtree-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zingtree-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zingtree/well-known/zingtree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zingtree-well-known.yml
- group: other
  href: https://artifacts.apis.io/zingtree/hosts/zingtree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zingtree-hosts.yml
- group: build
  href: https://artifacts.apis.io/zingtree/integrations/zingtree-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zingtree-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zingtree/vendors/zingtree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zingtree-vendors.yml
- group: build
  href: https://artifacts.apis.io/zingtree/packages/zingtree-packages.yml
  title: ''
  type: SDKs
  url: packages/zingtree-packages.yml
- group: build
  href: https://artifacts.apis.io/zingtree/packages/zingtree-packages.yml
  title: ''
  type: Packages
  url: packages/zingtree-packages.yml
- group: auth
  href: https://artifacts.apis.io/zingtree/security/zingtree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zingtree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zingtree/security/zingtree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zingtree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zingtree.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.zingtree.com/hc/en-us/sections/4553098508955-Zingtree-API
- group: docs
  title: ''
  type: APIReference
  url: https://help.zingtree.com/hc/en-us/articles/5048766502043-Zingtree-API
- group: operate
  title: ''
  type: Support
  url: https://help.zingtree.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://zingtree.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zingtree.com/en/pricing
- group: auth
  title: ''
  type: Security
  url: https://zingtree.com/en/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zingtree.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zingtree.com/en/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://zingtree.com/en/integrations
created: '2026-12-01'
description: Zingtree is a Larkspur, California company, founded in 2014, that makes a no-code platform for interactive decision trees and guided workflows. Contact centers and support teams use it for agent scripts, customer self-service guidance and internal processes. Its REST API is meant mainly for scheduled jobs after sessions end. Teams use it to search workflows (trees), pull session data, transcripts, notes and form entries, read event logs, manage agents and tags, and handle vault file uploads. For data exchange during a live session, Zingtree points developers to its webhooks.
json_schemas:
- name: GetApiV1VaultFilesFileuidResponse
  property_count: 1
  slug: zingtree-get-api-v1-vault-files-fileuid-response
- name: PutApiV1SessionFreezeRequest
  property_count: 2
  slug: zingtree-put-api-v1-session-freeze-request
- name: PutApiV1SessionFreezeResponse
  property_count: 2
  slug: zingtree-put-api-v1-session-freeze-response
jsonld:
- class_count: 3
  name: Zingtree Context
  property_count: 5
  slug: zingtree-context
layout: provider
modified: '2026-12-01'
name: Zingtree
nav: Providers
network: true
overview: 'Zingtree is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, Decision Trees, Workflow Automation, Contact Center, and Customer Service.


  The Zingtree catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zingtree''s developer surface includes CLI, authentication, documentation, API reference, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Zingtree Plans Pricing
  plan_count: 0
  slug: zingtree-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Zingtree Rate Limits
  slug: zingtree-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zingtree API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: zingtree-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 52.9
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zingtree Authentication
  slug: zingtree-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zingtree Domain Security
  slug: zingtree-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Zingtree Trust Center
  slug: zingtree-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: zingtree-freeze-session
  slug: zingtree-freeze-session
  url: https://artifacts.apis.io/zingtree/skills/zingtree-freeze-session.md
- name: zingtree-manage-vault-file
  slug: zingtree-manage-vault-file
  url: https://artifacts.apis.io/zingtree/skills/zingtree-manage-vault-file.md
slug: zingtree
tags:
- Company
- Decision Trees
- Workflow Automation
- Contact Center
- Customer Service
- Agent Guidance
- No-Code
website: https://zingtree.com/
---
