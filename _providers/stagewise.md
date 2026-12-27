---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: stagewise Agentic Access
  operation_count: 7
  slug: stagewise-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://docs.klex.bot
  baseurl_source: declared
  description: Agent discovery documents.
  name: stagewise Discovery API
  slug: stagewise-discovery-api
- baseURL: https://docs.klex.bot
  baseurl_source: declared
  description: Plain-text and Markdown surfaces.
  name: stagewise Markdown API
  slug: stagewise-markdown-api
- baseURL: https://docs.klex.bot
  baseurl_source: declared
  description: How the docs are organized.
  name: stagewise Navigation API
  slug: stagewise-navigation-api
- baseURL: https://docs.klex.bot
  baseurl_source: declared
  description: Enumerate and read documentation pages.
  name: stagewise Pages API
  slug: stagewise-pages-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/stagewise/agentic-access/stagewise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stagewise-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stagewise/rules/stagewise-rules.yml
  title: ''
  type: Spectral
  url: rules/stagewise-rules.yml
- group: design
  href: https://artifacts.apis.io/stagewise/json-ld/stagewise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stagewise-context.jsonld
- group: design
  href: https://artifacts.apis.io/stagewise/vocabulary/stagewise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stagewise-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stagewise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stagewise/data-model/stagewise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stagewise-data-model.yml
- group: build
  href: https://artifacts.apis.io/stagewise/cli/stagewise-cli.yml
  title: ''
  type: CLI
  url: cli/stagewise-cli.yml
- group: operate
  href: https://artifacts.apis.io/stagewise/changelog/stagewise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stagewise-changelog.yml
- group: design
  href: https://artifacts.apis.io/stagewise/conventions/stagewise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stagewise-conventions.yml
- group: operate
  href: https://artifacts.apis.io/stagewise/lifecycle/stagewise-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stagewise-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.klex.bot/
- group: design
  href: https://artifacts.apis.io/stagewise/lifecycle/stagewise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stagewise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stagewise/errors/stagewise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stagewise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stagewise/conformance/stagewise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stagewise-conformance.yml
- group: other
  href: https://artifacts.apis.io/stagewise/overlays/stagewise-klex-docs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stagewise-klex-docs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stagewise/llms/stagewise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stagewise-llms.txt
- group: agent
  href: https://artifacts.apis.io/stagewise/llms/stagewise-klex-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stagewise-klex-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/stagewise/well-known/stagewise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stagewise-well-known.yml
- group: other
  href: https://artifacts.apis.io/stagewise/hosts/stagewise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stagewise-hosts.yml
- group: build
  href: https://artifacts.apis.io/stagewise/integrations/stagewise-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stagewise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stagewise/vendors/stagewise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stagewise-vendors.yml
- group: build
  href: https://artifacts.apis.io/stagewise/packages/stagewise-packages.yml
  title: ''
  type: SDKs
  url: packages/stagewise-packages.yml
- group: build
  href: https://artifacts.apis.io/stagewise/packages/stagewise-packages.yml
  title: ''
  type: Packages
  url: packages/stagewise-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stagewise.io/reference/byok-setup
- group: auth
  href: https://artifacts.apis.io/stagewise/security/stagewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stagewise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stagewise.io/
- group: other
  title: ''
  type: Product
  url: https://ade.stagewise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stagewise.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stagewise.io/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://ade.stagewise.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stagewise-io
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/gkdGsDYaKA
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ade.stagewise.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stagewise.io/privacy-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.stagewise.io/legal-notice
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stagewise.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stagewise-io
- group: other
  title: ''
  type: X
  url: https://x.com/stagewise_io
created: '2026-12-23'
description: stagewise (stagewise GmbH) is a Y Combinator-backed applied-AI company based in Bielefeld, Germany and San Francisco that builds agent products. Its stagewise Agentic IDE is an open-source agent orchestrator for software engineers that runs locally and connects to any model from any provider, including bring-your-own-key provider subscriptions and custom or local OpenAI-compatible endpoints. The company also builds Klex Bots, AI teammates that work with their own identities and computers inside the tools a team already uses. It is also backed by TwentyTwo Ventures and BLAST VC.
image: https://www.stagewise.io/og-image.jpg
json_schemas:
- name: Navigation
  property_count: 8
  slug: stagewise-navigation
- name: Page
  property_count: 12
  slug: stagewise-page
- name: PagesIndex
  property_count: 4
  slug: stagewise-pages-index
jsonld:
- class_count: 11
  name: Stagewise Context
  property_count: 45
  slug: stagewise-context
layout: provider
modified: '2026-12-23'
name: stagewise
nav: Providers
network: true
overview: 'stagewise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Markdown API, Navigation API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Developer Tools, and IDE.


  The stagewise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stagewise''s developer surface includes CLI, changelog, API reference, documentation, getting-started guide, engineering blog, support, and 31 more developer resources.'
plans:
- name: stagewise Plans Pricing
  plan_count: 0
  slug: stagewise-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: stagewise Rate Limits
  slug: stagewise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: stagewise API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: stagewise-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 51.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 73.1
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: stagewise Authentication
  slug: stagewise-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: stagewise Domain Security
  slug: stagewise-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: read-klex-docs
  slug: stagewise-read-klex-docs
  url: https://artifacts.apis.io/stagewise/skills/stagewise-read-klex-docs.md
slug: stagewise
tags:
- Company
- Artificial Intelligence
- AI Agents
- Developer Tools
- IDE
- Open Source
- Y Combinator
website: https://www.stagewise.io/
---
