---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://github.com
  baseurl_source: declared
  description: The Docker API from GitKraken — 1 operation(s) for docker.
  name: GitKraken Docker API
  slug: gitkraken-docker-api
- baseURL: https://github.com
  baseurl_source: declared
  description: The Linux API from GitKraken — 1 operation(s) for linux.
  name: GitKraken Linux API
  slug: gitkraken-linux-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://gitkraken.com/feed
- group: commercial
  href: https://artifacts.apis.io/gitkraken/plans/gitkraken-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitkraken-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gitkraken/rules/gitkraken-rules.yml
  title: ''
  type: Spectral
  url: rules/gitkraken-rules.yml
- group: auth
  href: https://artifacts.apis.io/gitkraken/authentication/gitkraken-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitkraken-authentication.yml
- group: design
  href: https://artifacts.apis.io/gitkraken/conformance/gitkraken-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitkraken-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitkraken/llms/gitkraken-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitkraken-llms.txt
- group: other
  href: https://artifacts.apis.io/gitkraken/vendors/gitkraken-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitkraken-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gitkraken.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.gitkraken.com/gitkraken-client/terms-and-conditions/
- group: operate
  title: ''
  type: Roadmap
  url: https://gitkraken.com/git-client/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gitkraken.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gitkraken.com/media/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/gitkraken/gk-cli/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gitkraken.com/gitkraken-desktop/how-to-install/
- group: auth
  href: https://artifacts.apis.io/gitkraken/security/gitkraken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitkraken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gitkraken.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.gitkraken.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://gitkraken.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://gitkraken.com/blog
- group: commercial
  href: https://artifacts.apis.io/gitkraken/terms/gitkraken-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gitkraken-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gitkraken/privacy/gitkraken-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gitkraken-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gitkraken/compliance/gitkraken-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gitkraken-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitkraken/gitbench
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitkraken/MCP-Docs
coverage:
  checked: 2026-09-22
  detail: Documentation is HTML pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.gitkraken.com/openapi.json
  - status: 200
    url: https://api.gitkraken.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-22'
description: GitKraken provides a suite of developer tools for Git workflow, including a visual Git client, GitLens IDE extensions, AI‑assisted code assistance, and the GitKraken MCP platform. The company focuses on improving developer productivity, collaboration, and DevEx through integrated desktop, cloud, and AI solutions, serving millions of developers and enterprises worldwide.
finops:
- has_sources: true
  method: derived
  name: GitKraken Finops
  primary_unit: ''
  service_category: ''
  slug: gitkraken-finops
  template: true
image: https://gitkraken.com/wp-content/uploads/2026/06/GK_Default_OG-Image-1024x538.png
layout: provider
modified: '2026-10-06'
name: GitKraken
nav: Providers
network: true
overview: 'GitKraken is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Docker API and Linux API. Tagged areas include Developer Tools, Version Control, Artificial Intelligence, Collaboration, and Platform.


  The GitKraken catalog on APIs.io includes 1 Spectral governance ruleset.


  GitKraken''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: GitKraken Plans Pricing
  plan_count: 5
  slug: gitkraken-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: GitKraken API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: gitkraken-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 39.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 14.4
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 41.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gitkraken/gitkraken-2026-10-11T104919.png
security:
- kind: authentication
  name: GitKraken Authentication
  slug: gitkraken-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GitKraken Domain Security
  slug: gitkraken-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gitkraken
tags:
- Developer Tools
- Version Control
- Artificial Intelligence
- Collaboration
- Platform
website: https://www.gitkraken.com/
---
