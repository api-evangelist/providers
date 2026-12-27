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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://engine.hyperbeam.com
  baseurl_source: declared
  description: REST API for starting, listing, inspecting and ending Hyperbeam virtual browser sessions (Chromium, Android emulator, console emulator) and reading usage, served from https://engine.hyperbeam.com/v0 w
  name: Hyperbeam Dispatch API
  slug: hyperbeam-dispatch-api
- description: 'Per-session REST API for managing a running virtual browser (add/remove roles, bookmarks, set user permissions, remove users); requests go to the session''s embed URL with query parameters removed, so '
  name: Hyperbeam Session API
  slug: hyperbeam-session-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/hyperbeam/plans/hyperbeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperbeam-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/rules/hyperbeam-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperbeam-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/json-ld/hyperbeam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperbeam-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperbeam/vocabulary/hyperbeam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperbeam-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/data-model/hyperbeam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperbeam-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/components/hyperbeam-components.yml
  title: ''
  type: Components
  url: components/hyperbeam-components.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/conventions/hyperbeam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperbeam-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hyperbeam/authentication/hyperbeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperbeam-authentication.yml
- group: operate
  href: https://artifacts.apis.io/hyperbeam/lifecycle/hyperbeam-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hyperbeam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/lifecycle/hyperbeam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperbeam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperbeam/conformance/hyperbeam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperbeam-conformance.yml
- group: other
  href: https://artifacts.apis.io/hyperbeam/overlays/hyperbeam-dispatch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperbeam-dispatch-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hyperbeam/llms/hyperbeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperbeam-llms.txt
- group: other
  href: https://artifacts.apis.io/hyperbeam/a2a/hyperbeam-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hyperbeam-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hyperbeam/well-known/hyperbeam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperbeam-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperbeam/hosts/hyperbeam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperbeam-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyperbeam/integrations/hyperbeam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperbeam-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hyperbeam/vendors/hyperbeam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperbeam-vendors.yml
- group: build
  href: https://artifacts.apis.io/hyperbeam/packages/hyperbeam-packages.yml
  title: ''
  type: SDKs
  url: packages/hyperbeam-packages.yml
- group: build
  href: https://artifacts.apis.io/hyperbeam/packages/hyperbeam-packages.yml
  title: ''
  type: Packages
  url: packages/hyperbeam-packages.yml
- group: company
  title: ''
  type: Website
  url: https://hyperbeam.com/
- group: auth
  href: https://artifacts.apis.io/hyperbeam/security/hyperbeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbeam-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperbeam.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hyperbeam.com/home/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hyperbeam.com/rest-api/dispatch/dispatch-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperbeam
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hyperbeam.com/
- group: start
  title: ''
  type: SignUp
  url: https://hyperbeam.com/dashboard/
- group: commercial
  title: ''
  type: Pricing
  url: https://hyperbeam.com/#pricing_section
- group: operate
  title: ''
  type: Support
  url: https://showy-backpack-b3f.notion.site/Contact-Us-ad6c0bdc9d074923950a0df76ac516b0
- group: operate
  title: ''
  type: FAQ
  url: https://docs.hyperbeam.com/home/faq
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/D78RsGfQjq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HyperbeamAPI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperbeam-api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.hyperbeam.com/llms.txt
created: '2026-12-16'
description: 'Hyperbeam is an API that lets developers embed virtual computers in their web apps: open any third-party website or application in a cloud browser (Chromium, Android emulator or console emulator), stream it with synchronized audio and video to multiple participants, and add multi-user control with a few lines of code. The REST API dispatches and manages sessions, roles, permissions and bookmarks, with client SDKs for JavaScript and Unity. Backed by Y Combinator.'
image: https://hbdev-vids.hyperbeam.com/meta-image.png
json_schemas:
- name: DeleteV0VmSessionidResponse
  property_count: 1
  slug: hyperbeam-delete-v0-vm-sessionid-response
- name: GetV0VmResponse
  property_count: 2
  slug: hyperbeam-get-v0-vm-response
- name: GetV0VmSessionidResponse
  property_count: 5
  slug: hyperbeam-get-v0-vm-sessionid-response
jsonld:
- class_count: 3
  name: Hyperbeam Context
  property_count: 7
  slug: hyperbeam-context
layout: provider
modified: '2026-12-16'
name: Hyperbeam
nav: Providers
network: true
overview: 'Hyperbeam is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Dispatch API, and 1 more. Tagged areas include Company, Virtual Browser, Cloud Browser, Co-Browsing, and Embeddings.


  The Hyperbeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hyperbeam''s developer surface includes authentication, documentation, getting-started guide, API reference, signup flow, pricing, support, and 29 more developer resources.'
plans:
- name: Hyperbeam Plans Pricing
  plan_count: 3
  slug: hyperbeam-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Hyperbeam Rate Limits
  slug: hyperbeam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hyperbeam API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hyperbeam-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.6
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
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
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hyperbeam Authentication
  slug: hyperbeam-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hyperbeam Domain Security
  slug: hyperbeam-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: hyperbeam-manage-virtual-browser-session
  slug: hyperbeam-manage-virtual-browser-session
  url: https://artifacts.apis.io/hyperbeam/skills/hyperbeam-manage-virtual-browser-session.md
slug: hyperbeam
tags:
- Company
- Virtual Browser
- Cloud Browser
- Co-Browsing
- Embeddings
- Streaming
- Multiplayer
- Developer Tools
website: https://hyperbeam.com/
---
