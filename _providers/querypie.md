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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://dl.querypie.com
  baseurl_source: declared
  description: QueryPie API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: QueryPie API
  slug: querypie-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/querypie/plans/querypie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/querypie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/querypie/rules/querypie-rules.yml
  title: ''
  type: Spectral
  url: rules/querypie-rules.yml
- group: design
  href: https://artifacts.apis.io/querypie/vocabulary/querypie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/querypie-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/querypie/changelog/querypie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/querypie-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.querypie.com/
- group: design
  href: https://artifacts.apis.io/querypie/conformance/querypie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/querypie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/querypie/mcp/querypie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/querypie-mcp.yml
- group: auth
  href: https://artifacts.apis.io/querypie/well-known/querypie-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/querypie-help-security.txt
- group: auth
  href: https://artifacts.apis.io/querypie/well-known/querypie-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/querypie-app-security.txt
- group: agent
  href: https://artifacts.apis.io/querypie/well-known/querypie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/querypie-well-known.yml
- group: other
  href: https://artifacts.apis.io/querypie/hosts/querypie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/querypie-hosts.yml
- group: other
  href: https://artifacts.apis.io/querypie/vendors/querypie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/querypie-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.querypie.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.querypie.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.querypie.com/en/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.querypie.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.querypie.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.querypie.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.querypie.com/administrator-manual/web-apps/wac-quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.querypie.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/querypie
- group: auth
  href: https://artifacts.apis.io/querypie/security/querypie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/querypie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/querypie/security/querypie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/querypie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.querypie.com/
created: '2026-12-20'
description: QueryPie offers an Access Control Platform (ACP) that unifies permissions and monitoring for databases, systems, Kubernetes, and web applications, providing audit logs and data masking for security and compliance. It also provides an AI Platform (AIP) for enterprise AI workloads, including real‑time translation (Lingo) and AI agents that process user‑uploaded documents. The solutions target enterprise software teams and engineers needing governed access and AI capabilities.
image: https://www.querypie.com/api/og?locale=en&title=QueryPie+AI+%7C+Enterprise+AI+and+Access+Control&v=20260630&description=Agentic+AI+Platform+for+Enterprises.+Securely+connect+all+your+data+and+systems.+Operate+trusted+AI+with+built-in+security+and+governance.
layout: provider
mcp_servers:
- description: Remote MCP server at aip-docs.app.querypie.com.
  name: QueryPie MCP Server
  slug: querypie-mcp-yml
modified: '2026-12-20'
name: QueryPie
nav: Providers
network: true
overview: 'QueryPie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Access Control, AI Platform, Enterprise AI, Data Loss Prevention, and Real-Time Translation.


  The QueryPie catalog on APIs.io includes 1 Spectral governance ruleset.


  QueryPie''s developer surface includes changelog, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: QueryPie Plans Pricing
  plan_count: 3
  slug: querypie-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: QueryPie API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: querypie-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 30.2
    discoverability: 80.0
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
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QueryPie Domain Security
  slug: querypie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QueryPie Trust Center
  slug: querypie-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, CSA STAR
slug: querypie
tags:
- Access Control
- AI Platform
- Enterprise AI
- Data Loss Prevention
- Real-Time Translation
- Kubernetes
website: https://www.querypie.com/
---
