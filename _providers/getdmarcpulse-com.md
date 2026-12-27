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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DMARCPulse Agentic Access
  operation_count: 4
  slug: getdmarcpulse-com-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://getdmarcpulse.com
  baseurl_source: declared
  description: The Badge API from DMARCPulse, for badge.
  name: DMARCPulse Badge API
  slug: getdmarcpulse-com-badge-api
- baseURL: https://getdmarcpulse.com
  baseurl_source: declared
  description: The Check API from DMARCPulse, for check.
  name: DMARCPulse Check API
  slug: getdmarcpulse-com-check-api
- baseURL: https://getdmarcpulse.com
  baseurl_source: declared
  description: The Compare API from DMARCPulse, for compare.
  name: DMARCPulse Compare API
  slug: getdmarcpulse-com-compare-api
- baseURL: https://getdmarcpulse.com
  baseurl_source: declared
  description: The Live Audit API from DMARCPulse, for live audit.
  name: DMARCPulse Live Audit API
  slug: getdmarcpulse-com-live-audit-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/getdmarcpulse-com/agentic-access/getdmarcpulse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getdmarcpulse-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getdmarcpulse-com/plans/getdmarcpulse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdmarcpulse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/rules/getdmarcpulse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getdmarcpulse-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/getdmarcpulse-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/components/getdmarcpulse-com-components.yml
  title: ''
  type: Components
  url: components/getdmarcpulse-com-components.yml
- group: build
  href: https://artifacts.apis.io/getdmarcpulse-com/cli/getdmarcpulse-com-cli.yml
  title: ''
  type: CLI
  url: cli/getdmarcpulse-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/getdmarcpulse-com/changelog/getdmarcpulse-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getdmarcpulse-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/conventions/getdmarcpulse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getdmarcpulse-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://getdmarcpulse.com/privacy
- group: auth
  href: https://artifacts.apis.io/getdmarcpulse-com/authentication/getdmarcpulse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getdmarcpulse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/lifecycle/getdmarcpulse-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getdmarcpulse-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/errors/getdmarcpulse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getdmarcpulse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getdmarcpulse-com/conformance/getdmarcpulse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getdmarcpulse-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getdmarcpulse-com/overlays/getdmarcpulse-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getdmarcpulse-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getdmarcpulse-com/llms/getdmarcpulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getdmarcpulse-com-llms.txt
- group: build
  href: https://artifacts.apis.io/getdmarcpulse-com/mcp/getdmarcpulse-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getdmarcpulse-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getdmarcpulse-com/mcp/getdmarcpulse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getdmarcpulse-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getdmarcpulse-com/well-known/getdmarcpulse-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getdmarcpulse-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getdmarcpulse-com/well-known/getdmarcpulse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdmarcpulse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdmarcpulse-com/hosts/getdmarcpulse-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getdmarcpulse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdmarcpulse-com/vendors/getdmarcpulse-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getdmarcpulse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getdmarcpulse-com/packages/getdmarcpulse-com-packages.yml
  title: ''
  type: SDKs
  url: packages/getdmarcpulse-com-packages.yml
- group: build
  href: https://artifacts.apis.io/getdmarcpulse-com/packages/getdmarcpulse-com-packages.yml
  title: ''
  type: Packages
  url: packages/getdmarcpulse-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://getdmarcpulse.com/guides/resend-cloudflare-dmarc-setup
- group: auth
  href: https://artifacts.apis.io/getdmarcpulse-com/security/getdmarcpulse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getdmarcpulse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getdmarcpulse-com/security/getdmarcpulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdmarcpulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdmarcpulse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getdmarcpulse.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://getdmarcpulse.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getdmarcpulse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getdmarcpulse.com/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://getdmarcpulse.com/refund
- group: agent
  title: ''
  type: LLMsTxt
  url: https://getdmarcpulse.com/llms.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://getdmarcpulse.com/.well-known/apis.json
created: '2026-12-24'
description: DMARCPulse is an email-authentication monitoring service from the SlateRule portfolio that checks a domain's DMARC, SPF, DKIM, BIMI and MX records over DNS-over-HTTPS. It counts SPF's 10-DNS-lookup budget recursively, simulates spoofed-sender delivery, ingests DMARC RUA XML aggregate reports, and publishes a keyless public check API, embeddable SVG status badges and setup guides for common mail providers. Paid plans are billed through Polar.sh as merchant of record.
image: https://getdmarcpulse.com/og-image.png
layout: provider
mcp_servers:
- description: DMARCPulse ships two MCP surfaces. A hosted, stateless Streamable HTTP server at https://getdmarcpulse.com/mcp (listed as the MCP property in the provider's /.well-known/apis.json) answered initialize
  name: DMARCPulse MCP Server
  slug: dmarcpulse-mcp-server
modified: '2026-12-24'
name: DMARCPulse
nav: Providers
network: true
overview: 'DMARCPulse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Badge API, Check API, Compare API, and 1 more. Tagged areas include Company, DMARC, SPF, DKIM, and BIMI.


  The DMARCPulse catalog on APIs.io includes 1 Spectral governance ruleset.


  DMARCPulse''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, pricing, and 28 more developer resources.'
plans:
- name: DMARCPulse Plans Pricing
  plan_count: 4
  slug: getdmarcpulse-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: DMARCPulse Rate Limits
  slug: getdmarcpulse-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: DMARCPulse API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: getdmarcpulse-com-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 50.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 56.3
    developer_ergonomics: 50.6
    discoverability: 91.7
    operational_transparency: 23.8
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
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DMARCPulse Authentication
  slug: getdmarcpulse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DMARCPulse Domain Security
  slug: getdmarcpulse-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DMARCPulse Vulnerability Disclosure
  slug: getdmarcpulse-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: audit-domain-email-auth
  slug: getdmarcpulse-com-audit-domain-email-auth
  url: https://artifacts.apis.io/getdmarcpulse-com/skills/getdmarcpulse-com-audit-domain-email-auth.md
- name: compare-domains
  slug: getdmarcpulse-com-compare-domains
  url: https://artifacts.apis.io/getdmarcpulse-com/skills/getdmarcpulse-com-compare-domains.md
slug: getdmarcpulse-com
tags:
- Company
- DMARC
- SPF
- DKIM
- BIMI
- Email Security
- DNS
- Email Authentication
website: https://getdmarcpulse.com/
---
