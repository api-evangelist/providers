---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
- description: Free, read-only, open-access Model Context Protocol server (Streamable HTTP) over the ISO 20022 Navigator reference data. Its tools explain ISO 20022 Bank Transaction Codes, describe ISO 20022 message
  name: ISO 20022 Navigator MCP Server
  slug: iso20022-navigator-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/isonavigator-io/rate-limits/isonavigator-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isonavigator-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/isonavigator-io/plans/isonavigator-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/isonavigator-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/isonavigator-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/isonavigator-io/changelog/isonavigator-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/isonavigator-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/isonavigator-io/conventions/isonavigator-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/isonavigator-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/isonavigator-io/lifecycle/isonavigator-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/isonavigator-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isonavigator-io/conformance/isonavigator-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isonavigator-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/isonavigator-io/mcp/isonavigator-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/isonavigator-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/isonavigator-io/hosts/isonavigator-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/isonavigator-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/isonavigator-io/vendors/isonavigator-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/isonavigator-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/isonavigator-io/security/isonavigator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isonavigator-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isonavigator.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.isonavigator.io/iso20022/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.isonavigator.io/articles
- group: company
  title: ''
  type: About
  url: https://www.isonavigator.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kreativeManish
created: '2026-12-25'
description: 'ISO Navigator (isonavigator.io) is a free, searchable reference for the ISO standards behind finance and data, built by financial systems expert Manish Patel: quick lookups for country and currency codes, IBAN, BIC, ISIN, LEI, MIC, CFI and more, plus ISO 20022 Navigator, a full reference app for the ISO 20022 financial messaging standard. ISO 20022 Navigator exposes its reference data to AI assistants through a free, read-only, open-access remote MCP server that explains bank transaction codes, message definitions, legacy-to-ISO 20022 mappings (SWIFT MT, NACHA, CHAPS), the payment schemes that use a message, and external code sets. Not affiliated with ISO or Swift.'
image: https://www.isonavigator.io/iso20022/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.isonavigator.io over streamable HTTP; 4 tools listed.
  name: ISO 20022 Navigator MCP
  slug: iso20022-navigator
modified: '2026-12-25'
name: ISO Navigator
nav: Providers
network: true
overview: 'ISO Navigator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ISO 20022, Financial Messaging, Payments, Standards, and Reference Data.


  ISO Navigator''s developer surface includes changelog, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: ISO Navigator Plans Pricing
  plan_count: 1
  slug: isonavigator-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ISO Navigator Rate Limits
  slug: isonavigator-io-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 20.4
      score: 5.6
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ISO Navigator Authentication
  slug: isonavigator-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ISO Navigator Domain Security
  slug: isonavigator-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: iso20022-navigator
  slug: isonavigator-io-iso20022-navigator
  url: https://artifacts.apis.io/isonavigator-io/skills/isonavigator-io-iso20022-navigator.md
slug: isonavigator-io
tags:
- ISO 20022
- Financial Messaging
- Payments
- Standards
- Reference Data
- MCP
- Banking
- Code Sets
website: https://isonavigator.io/
---
