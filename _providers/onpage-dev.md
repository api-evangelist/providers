---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: 'OnPage.dev API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OnPage.dev API
  slug: onpage-dev-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/onpage-dev/rules/onpage-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/onpage-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/onpage-dev/vocabulary/onpage-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onpage-dev-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/onpage-dev/changelog/onpage-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onpage-dev-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/seoonpage/seo-mcp-server/security/policy
- group: design
  href: https://artifacts.apis.io/onpage-dev/conformance/onpage-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onpage-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onpage-dev/llms/onpage-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onpage-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/onpage-dev/mcp/onpage-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onpage-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/onpage-dev/well-known/onpage-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onpage-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/onpage-dev/well-known/onpage-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onpage-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/onpage-dev/hosts/onpage-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onpage-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/onpage-dev/vendors/onpage-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onpage-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://onpage.dev/guides/what-is-llms-txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://onpage.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://onpage.dev/mcp
- group: auth
  href: https://artifacts.apis.io/onpage-dev/security/onpage-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onpage-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onpage-dev/security/onpage-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onpage-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onpage.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onpage.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onpage.dev/terms
coverage:
  checked: '2026-11-20'
  detail: The provider's documentation is a web UI without any published OpenAPI, AsyncAPI, GraphQL, or MCP spec.
  evidence:
  - status: 200
    url: https://onpage.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OnPage.dev provides free SEO and AI visibility tools that scan websites for technical SEO issues, AI content detection, and schema validation. Users can test robots.txt, generate llms.txt files, check Google snippets, and evaluate redirects, Open Graph data, and mobile-first rendering. The platform offers a suite of automated checks without requiring an account, emphasizing privacy by not storing scanned content or tracking users.
image: https://onpage.dev/og/seo-ai-visibility-check.png
layout: provider
mcp_servers:
- description: Remote MCP server at onpage.dev.
  name: OnPage.dev MCP Server
  slug: onpage-dev-mcp-yml
modified: '2026-11-19'
name: OnPage.dev
nav: Providers
network: true
overview: 'OnPage.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Privacy-Focused, and Web Utilities.


  The OnPage.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  OnPage.dev''s developer surface includes changelog, documentation, getting-started guide, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: OnPage.dev API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: onpage-dev-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 13.2
      score: 20.1
      weight: 0.15
    base: 24.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OnPage.dev Domain Security
  slug: onpage-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: OnPage.dev Vulnerability Disclosure
  slug: onpage-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onpage-dev
tags:
- SEO
- Artificial Intelligence
- Privacy-Focused
- Web Utilities
website: https://onpage.dev/
---
