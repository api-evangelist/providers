---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: open
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SignetRoom Agentic Access
  operation_count: 2
  slug: signetroom-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public REST API for verifying a domain's live security posture (TLS, HSTS, DMARC, SPF, CAA, DNSSEC, RFC 9116 security.txt) and for rendering SignetRoom trust badges. The published OpenAPI 3.1.0 descri
  name: SignetRoom Public API
  slug: signetroom-public-api
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/signetroom-com/integrations/signetroom-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/signetroom-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/signetroom-com/agentic-access/signetroom-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signetroom-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/signetroom-com/plans/signetroom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signetroom-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/rules/signetroom-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signetroom-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/signetroom-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/components/signetroom-com-components.yml
  title: ''
  type: Components
  url: components/signetroom-com-components.yml
- group: build
  href: https://artifacts.apis.io/signetroom-com/cli/signetroom-com-cli.yml
  title: ''
  type: CLI
  url: cli/signetroom-com-cli.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/conventions/signetroom-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signetroom-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://signetroom.com/privacy
- group: auth
  href: https://artifacts.apis.io/signetroom-com/authentication/signetroom-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signetroom-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/signetroom-com/lifecycle/signetroom-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signetroom-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/lifecycle/signetroom-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signetroom-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/errors/signetroom-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signetroom-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signetroom-com/conformance/signetroom-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signetroom-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/signetroom-com/overlays/signetroom-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signetroom-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/signetroom-com/llms/signetroom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signetroom-com-llms.txt
- group: build
  href: https://artifacts.apis.io/signetroom-com/mcp/signetroom-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/signetroom-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signetroom-com/mcp/signetroom-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signetroom-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signetroom-com/well-known/signetroom-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signetroom-com-security.txt
- group: agent
  href: https://artifacts.apis.io/signetroom-com/well-known/signetroom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signetroom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signetroom-com/hosts/signetroom-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signetroom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signetroom-com/vendors/signetroom-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signetroom-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/signetroom-com/packages/signetroom-com-packages.yml
  title: ''
  type: SDKs
  url: packages/signetroom-com-packages.yml
- group: build
  href: https://artifacts.apis.io/signetroom-com/packages/signetroom-com-packages.yml
  title: ''
  type: Packages
  url: packages/signetroom-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://signetroom.com/guides/b2b-trust-center-setup
- group: docs
  title: ''
  type: APIReference
  url: https://signetroom.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/signetroom-com/security/signetroom-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signetroom-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signetroom-com/security/signetroom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signetroom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signetroom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://signetroom.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://signetroom.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signetroom.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signetroom.com/privacy
created: '2026-12-24'
description: SignetRoom hosts NDA-gated buyer trust centers that let a vendor publish SOC 2 reports, pen-test summaries, DPA counterparts, and other security evidence behind a clickwrap NDA with recorded SHA-256 access receipts. Each trust room exposes a live TLS, HSTS, DMARC, SPF, CAA, DNSSEC, and RFC 9116 security.txt posture scorecard, a GDPR Article 28 subprocessor change log with RSS/JSON feeds, SIG-Lite and CAIQ-Lite questionnaire answers, a compliance renewal calendar, and embeddable trust badges. Checkout is handled by Polar.sh as merchant of record, and the platform publishes an OpenAPI description and an MCP endpoint for programmatic trust-room automation.
image: https://signetroom.com/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at signetroom.com over streamable HTTP; 1 tool listed.
  name: SignetRoom MCP Server
  slug: signetroom-mcp
modified: '2026-12-24'
name: SignetRoom
nav: Providers
network: true
overview: 'SignetRoom publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Trust Center, Security Compliance, NDA, GDPR Article 28, and Sub Processors.


  The SignetRoom catalog on APIs.io includes 1 Spectral governance ruleset.


  SignetRoom''s developer surface includes CLI, authentication, getting-started guide, API reference, documentation, pricing, and 27 more developer resources.'
plans:
- name: SignetRoom Plans Pricing
  plan_count: 3
  slug: signetroom-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: SignetRoom Rate Limits
  slug: signetroom-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: SignetRoom API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: signetroom-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 44.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 28.6
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 16.7
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SignetRoom Authentication
  slug: signetroom-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SignetRoom Domain Security
  slug: signetroom-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SignetRoom Vulnerability Disclosure
  slug: signetroom-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: signetroom-com-check-trust-posture
  slug: signetroom-com-check-trust-posture
  url: https://artifacts.apis.io/signetroom-com/skills/signetroom-com-check-trust-posture.md
slug: signetroom-com
tags:
- Trust Center
- Security Compliance
- NDA
- GDPR Article 28
- Sub Processors
- SOC 2
- Security Headers
- Vendor Risk
- Security.txt
website: https://signetroom.com/
---
