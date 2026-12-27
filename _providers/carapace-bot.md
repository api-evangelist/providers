---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Self-hosted Carapace API. Per the project docs, the control-plane server (FastAPI on Cloud Run, default URL https://<prefix>-server-<project number>.<region>.run.app) stores sealed secrets, API keys, '
  name: Carapace Server API
  slug: carapace-server-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/carapace-bot/rate-limits/carapace-bot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carapace-bot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carapace-bot/plans/carapace-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carapace-bot-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/carapace-bot/cli/carapace-bot-cli.yml
  title: ''
  type: CLI
  url: cli/carapace-bot-cli.yml
- group: operate
  href: https://artifacts.apis.io/carapace-bot/changelog/carapace-bot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carapace-bot-changelog.yml
- group: design
  href: https://artifacts.apis.io/carapace-bot/conventions/carapace-bot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/carapace-bot-conventions.yml
- group: design
  href: https://artifacts.apis.io/carapace-bot/conventions/carapace-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carapace-bot-conventions.yml
- group: start
  href: https://artifacts.apis.io/carapace-bot/sandbox/carapace-bot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/carapace-bot-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/carapace-bot/authentication/carapace-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carapace-bot-authentication.yml
- group: design
  href: https://artifacts.apis.io/carapace-bot/lifecycle/carapace-bot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carapace-bot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carapace-bot/errors/carapace-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carapace-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carapace-bot/conformance/carapace-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carapace-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carapace-bot/well-known/carapace-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carapace-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/carapace-bot/hosts/carapace-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carapace-bot-hosts.yml
- group: build
  href: https://artifacts.apis.io/carapace-bot/integrations/carapace-bot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/carapace-bot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/carapace-bot/vendors/carapace-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carapace-bot-vendors.yml
- group: build
  href: https://artifacts.apis.io/carapace-bot/packages/carapace-bot-packages.yml
  title: ''
  type: SDKs
  url: packages/carapace-bot-packages.yml
- group: build
  href: https://artifacts.apis.io/carapace-bot/packages/carapace-bot-packages.yml
  title: ''
  type: Packages
  url: packages/carapace-bot-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://vercel.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://carapace.bot/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/99darwin/carapace-oss/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/99darwin/carapace-oss/blob/main/docs/SELF_HOST.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/99darwin/carapace-oss
- group: operate
  title: ''
  type: Support
  url: https://github.com/99darwin/carapace-oss/issues
- group: auth
  title: ''
  type: Security
  url: https://github.com/99darwin/carapace-oss/blob/main/SECURITY.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/99darwin/carapace-oss/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/carapace-bot/security/carapace-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carapace-bot-domain-security.yml
created: '2026-11-03'
description: 'Carapace (carapace.bot) is an open-source, Apache-2.0 secret broker for AI agents: "your agent uses the secret, never sees it." Secrets are sealed locally to a Cloud KMS key and decrypt only inside an attested AMD SEV Confidential VM running in the user''s own GCP project; the enclave injects them into outbound requests only to hosts the secret''s policy allows, redacts them from responses, and issues a signed receipt for every authorized use. Agents hold a Carapace API key and call through the carapace CLI. Self-hosted; the site labels it beta and not independently audited. Source is published at github.com/99darwin/carapace-oss.'
image: https://carapace.bot/opengraph-image?62bae02cd37b3990
layout: provider
modified: '2026-11-03'
name: Carapace
nav: Providers
network: true
overview: 'Carapace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Secrets Management, Confidential Computing, and Security.


  Carapace''s developer surface includes CLI, changelog, sandbox, authentication, API reference, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Carapace Plans Pricing
  plan_count: 1
  slug: carapace-bot-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Carapace Rate Limits
  slug: carapace-bot-rate-limits
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 33.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 66.1
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carapace-bot/carapace-bot-2026-12-08T195354.png
security:
- kind: authentication
  name: Carapace Authentication
  slug: carapace-bot-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Carapace Domain Security
  slug: carapace-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carapace-bot
tags:
- Company
- AI Agents
- Secrets Management
- Confidential Computing
- Security
- Open Source
- Google Cloud
- Self-Hosted
website: https://carapace.bot/
---
