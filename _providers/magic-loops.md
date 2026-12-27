---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Magic Loops lets a Loop start from an API trigger block, giving each Loop its own API URL (with file upload, CORS and sample request snippets in Python and TypeScript, per the provider changelog) so e
  name: Magic Loops Loop API Triggers
  slug: magic-loops-loop-api-triggers
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/magic-loops/plans/magic-loops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magic-loops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magic-loops/changelog/magic-loops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/magic-loops-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://magicloops.dev/trust
- group: other
  href: https://artifacts.apis.io/magic-loops/hosts/magic-loops-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magic-loops-hosts.yml
- group: build
  href: https://artifacts.apis.io/magic-loops/integrations/magic-loops-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/magic-loops-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/magic-loops/vendors/magic-loops-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/magic-loops-vendors.yml
- group: auth
  href: https://artifacts.apis.io/magic-loops/security/magic-loops-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magic-loops-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magic-loops/security/magic-loops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magic-loops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicloops.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magicloops.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magicloops.dev/docs/intro
- group: company
  title: ''
  type: Blog
  url: https://blog.magicloops.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://magicloops.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://magicloops.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magicloops
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magicloops.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicloops.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/cxuzspatws
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magicloops/
coverage:
  checked: '2026-12-23'
  detail: docs.magicloops.dev is a Docusaurus glossary (its "API Endpoint" and "Authorization Token" pages are one-line definitions) and the only trace of the per-Loop API trigger is the magicloops.dev changelog; no OpenAPI, AsyncAPI, GraphQL or MCP contract was found on magicloops.dev or docs.magicloops.dev, and api.magicloops.dev does not resolve.
  evidence:
  - status: 200
    url: https://docs.magicloops.dev/docs/api-endpoint
  - status: 200
    url: https://docs.magicloops.dev/docs/authorization-token
  - status: 200
    url: https://magicloops.dev/changelog
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Magic Loops is a Y Combinator-backed platform that combines large language models and code to create simple automations. Users chat with an AI Loop Creator to build Loops, automated workflows composed of triggers, modular Blocks, variables and external API integrations, and can also build and publish small AI-powered apps on magicloops.app. Free-plan Loops are public, paid plans add private Loops and more credits, and documentation lives at docs.magicloops.dev.
image: https://magicloops.dev/images/preview.png
layout: provider
modified: '2026-12-23'
name: Magic Loops
nav: Providers
network: true
overview: 'Magic Loops is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Artificial Intelligence, LLM, and Workflows.


  Magic Loops'' developer surface includes changelog, documentation, getting-started guide, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Magic Loops Plans Pricing
  plan_count: 6
  slug: magic-loops-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Magic Loops Rate Limits
  slug: magic-loops-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magic Loops Domain Security
  slug: magic-loops-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Magic Loops Trust Center
  slug: magic-loops-trust-center
  summary_line: SOC 2
slug: magic-loops
tags:
- Company
- Automation
- Artificial Intelligence
- LLM
- Workflows
- No-Code
- Y Combinator
website: https://magicloops.dev
---
