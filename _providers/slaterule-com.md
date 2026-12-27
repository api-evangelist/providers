---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SlateRule Agentic Access
  operation_count: 25
  slug: slaterule-com-agentic-access
  summary_line: 25 operations · 6 acting
api_count: 7
apis:
- baseURL: https://slaterule.com
  baseurl_source: declared
  description: 'Suite-level API from the SlateRule hub: suite checks and stack audits for a public domain, multi-domain agency audits, and embeddable SVG suite rating badges.'
  name: SlateRule Public API
  slug: slaterule-com
- baseURL: https://verisbom.com
  baseurl_source: declared
  description: VeriSBOM API for EU Cyber Resilience Act SBOM checks and analysis, pass exports and verification badges.
  name: VeriSBOM Public API
  slug: slaterule-com-verisbom
- baseURL: https://getdmarcpulse.com
  baseurl_source: declared
  description: DMARCPulse API for DMARC, SPF, DKIM and BIMI DNS checks, live audits, domain comparison and badges.
  name: DMARCPulse Public API
  slug: slaterule-com-dmarcpulse
- baseURL: https://eaapulse.com
  baseurl_source: declared
  description: EAAPulse API for European Accessibility Act / WCAG 2.2 AA scans and checks, plus badges.
  name: EAAPulse Public API
  slug: slaterule-com-eaapulse
- baseURL: https://scriptvouch.com
  baseurl_source: declared
  description: ScriptVouch API for PCI DSS 4.0 payment-page script integrity scans, checks and diffs, plus badges.
  name: ScriptVouch Public API
  slug: slaterule-com-scriptvouch
- baseURL: https://signetroom.com
  baseurl_source: declared
  description: SignetRoom API for trust-room posture checks and verification badges.
  name: SignetRoom Public API
  slug: slaterule-com-signetroom
- baseURL: https://breachrate.com
  baseurl_source: declared
  description: BreachRate API for external security rating scans, domain comparison and badges.
  name: BreachRate Public API
  slug: slaterule-com-breachrate
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/slaterule-com/agentic-access/slaterule-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slaterule-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/slaterule-com/rate-limits/slaterule-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slaterule-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slaterule-com/plans/slaterule-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slaterule-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slaterule-com/rules/slaterule-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slaterule-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/slaterule-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slaterule-com/components/slaterule-com-components.yml
  title: ''
  type: Components
  url: components/slaterule-com-components.yml
- group: build
  href: https://artifacts.apis.io/slaterule-com/cli/slaterule-com-cli.yml
  title: ''
  type: CLI
  url: cli/slaterule-com-cli.yml
- group: design
  href: https://artifacts.apis.io/slaterule-com/conventions/slaterule-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slaterule-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://slaterule.com/privacy
- group: auth
  href: https://artifacts.apis.io/slaterule-com/authentication/slaterule-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slaterule-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/slaterule-com/errors/slaterule-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slaterule-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slaterule-com/conformance/slaterule-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slaterule-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/slaterule-com/overlays/slaterule-com-breachrate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slaterule-com-breachrate-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/slaterule-com/llms/slaterule-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slaterule-com-llms.txt
- group: build
  href: https://artifacts.apis.io/slaterule-com/mcp/slaterule-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/slaterule-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/slaterule-com/mcp/slaterule-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slaterule-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-verisbom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-verisbom-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-signetroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-signetroom-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-scriptvouch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-scriptvouch-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-getdmarcpulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-getdmarcpulse-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-eaapulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-eaapulse-security.txt
- group: auth
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-breachrate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slaterule-com-breachrate-security.txt
- group: agent
  href: https://artifacts.apis.io/slaterule-com/well-known/slaterule-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slaterule-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slaterule-com/hosts/slaterule-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slaterule-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/slaterule-com/integrations/slaterule-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slaterule-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slaterule-com/vendors/slaterule-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slaterule-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slaterule-com/security/slaterule-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slaterule-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slaterule-com/security/slaterule-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slaterule-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slaterule.com/
- group: other
  title: ''
  type: APIsJSON
  url: https://slaterule.com/.well-known/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://slaterule.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://slaterule.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slaterule.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slaterule.com/privacy
- group: other
  title: ''
  type: Feed
  url: https://slaterule.com/feed.xml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/karimdjermoun-svg/slaterule-grok-plugin
- group: operate
  title: ''
  type: Support
  url: mailto:support@slaterule.com
created: '2026-12-24'
description: 'SlateRule is the parent hub of a suite of web-delivered B2B security, compliance and trust products: BreachRate (external security rating), VeriSBOM (EU Cyber Resilience Act SBOM and VEX compliance), SignetRoom (security trust center and NDA-gated evidence vault), ScriptVouch (PCI DSS 4.0 script integrity monitoring), EAAPulse (European Accessibility Act / WCAG 2.2 AA checks) and DMARCPulse (DMARC, SPF, DKIM and BIMI telemetry), plus the free Proofwyn and URLTruth trust tools. The hub publishes per-domain verification certificates, embeddable verification badges, a public stack-audit and suite-check JSON API described in OpenAPI, an APIs.json index of the suite''s APIs, and a remote MCP server, with an All-Access subscription sold through Polar.sh.'
image: https://slaterule.com/og-image.png
layout: provider
mcp_servers:
- description: Hosted remote MCP server (Streamable HTTP) run by SlateRule. It exposes seven read-only, keyless check tools that front the public check endpoints of SlateRule and its instruments (DMARCPulse, EAAPuls
  name: SlateRule MCP Server
  slug: slaterule-mcp-server
modified: '2026-12-24'
name: SlateRule
nav: Providers
network: true
overview: 'SlateRule publishes 7 API contracts indexed on the [APIs.io](https://apis.io/) network, including Public API, VeriSBOM Public API, DMARCPulse Public API, and 4 more. Tagged areas include Company, Security, Compliance, Web Trust, and Security Ratings.


  The SlateRule catalog on APIs.io includes 1 Spectral governance ruleset.


  SlateRule''s developer surface includes CLI, authentication, documentation, pricing, support, and 33 more developer resources.'
plans:
- name: SlateRule Plans Pricing
  plan_count: 2
  slug: slaterule-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: SlateRule Rate Limits
  slug: slaterule-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SlateRule API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: slaterule-com-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 46.4
    developer_ergonomics: 36.6
    discoverability: 96.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.3
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SlateRule Authentication
  slug: slaterule-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SlateRule Domain Security
  slug: slaterule-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SlateRule Vulnerability Disclosure
  slug: slaterule-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: slaterule-com-scan-and-badge
  slug: slaterule-com-scan-and-badge
  url: https://artifacts.apis.io/slaterule-com/skills/slaterule-com-scan-and-badge.md
- name: scriptvouch-pci-script-check
  slug: slaterule-com-scriptvouch-pci-script-check
  url: https://artifacts.apis.io/slaterule-com/skills/slaterule-com-scriptvouch-pci-script-check.md
slug: slaterule-com
tags:
- Company
- Security
- Compliance
- Web Trust
- Security Ratings
- SBOM
- DMARC
- Accessibility
- PCI DSS
- Trust Center
- MCP
website: https://slaterule.com/
---
