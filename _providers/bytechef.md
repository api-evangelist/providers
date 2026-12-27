---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Embedded Public V1 API for ByteChef
  name: Embedded Public V1 API
  slug: embedded-public-v1-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bytechef/plans/bytechef-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bytechef-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bytechef/vocabulary/bytechef-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bytechef-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/bytechef/authentication/bytechef-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bytechef-authentication.yml
- group: design
  href: https://artifacts.apis.io/bytechef/conformance/bytechef-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bytechef-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bytechef/llms/bytechef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bytechef-llms.txt
- group: agent
  href: https://artifacts.apis.io/bytechef/well-known/bytechef-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bytechef-well-known.yml
- group: other
  href: https://artifacts.apis.io/bytechef/hosts/bytechef-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bytechef-hosts.yml
- group: other
  href: https://artifacts.apis.io/bytechef/vendors/bytechef-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bytechef-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.bytechef.io/integrations/webhook
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bytechef.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bytechef.io/reference/components/google-application-setup_v1
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bytechef.io/reference
- group: auth
  href: https://artifacts.apis.io/bytechef/security/bytechef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bytechef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bytechef.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bytechef.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bytechef.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bytechef.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bytechef.io/register
- group: start
  title: ''
  type: Login
  url: https://app.bytechef.io/login
- group: company
  title: ''
  type: Blog
  url: https://blog.bytechef.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bytechefhq
- group: operate
  title: ''
  type: Support
  url: https://www.bytechef.io/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bytechefhq/bytechef
created: '2026-10-16'
description: ByteChef provides an open-source workflow automation platform powered by AI agents. It enables users to create multi-step workflows that integrate SaaS tools, databases, and internal systems without vendor lock‑in. The platform offers a BETA version with embedded and enterprise options, flexible pricing, and a focus on data ownership and visibility. Users can build, deploy, and scale intelligent automations across their organization, leveraging a rich library of integrations and AI capabilities.
image: https://www.bytechef.io/bytechef-cover-image.png
layout: provider
modified: '2026-10-16'
name: ByteChef
nav: Providers
network: true
overview: 'ByteChef is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Artificial Intelligence, Open Source, Workflows, and Integration.


  ByteChef''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, signup flow, and 16 more developer resources.'
plans:
- name: ByteChef Plans Pricing
  plan_count: 6
  slug: bytechef-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 26.2
  previous_composite: 31.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bytechef/bytechef-2026-11-03T122859.png
security:
- kind: authentication
  name: ByteChef Authentication
  slug: bytechef-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ByteChef Domain Security
  slug: bytechef-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bytechef
tags:
- Automation
- Artificial Intelligence
- Open Source
- Workflows
- Integration
- Company
website: https://bytechef.io/
---
