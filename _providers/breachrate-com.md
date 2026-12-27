---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BreachRate Agentic Access
  operation_count: 3
  slug: breachrate-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Deterministic breach-readiness rating and continuous external exposure posture. Submit a domain to /api/scan to receive a 0-950 score and verifiable evidence, compare two domains with /api/compare, or
  name: BreachRate Public API
  slug: breachrate-public-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/breachrate-com/agentic-access/breachrate-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/breachrate-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/breachrate-com/plans/breachrate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/breachrate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/breachrate-com/rules/breachrate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/breachrate-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/breachrate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/breachrate-com/components/breachrate-com-components.yml
  title: ''
  type: Components
  url: components/breachrate-com-components.yml
- group: build
  href: https://artifacts.apis.io/breachrate-com/cli/breachrate-com-cli.yml
  title: ''
  type: CLI
  url: cli/breachrate-com-cli.yml
- group: design
  href: https://artifacts.apis.io/breachrate-com/conventions/breachrate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/breachrate-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://breachrate.com/privacy
- group: design
  href: https://artifacts.apis.io/breachrate-com/errors/breachrate-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/breachrate-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/breachrate-com/conformance/breachrate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/breachrate-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/breachrate-com/overlays/breachrate-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/breachrate-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/breachrate-com/llms/breachrate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breachrate-com-llms.txt
- group: build
  href: https://artifacts.apis.io/breachrate-com/mcp/breachrate-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/breachrate-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/breachrate-com/mcp/breachrate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/breachrate-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/breachrate-com/well-known/breachrate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/breachrate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/breachrate-com/well-known/breachrate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/breachrate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/breachrate-com/hosts/breachrate-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/breachrate-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/breachrate-com/integrations/breachrate-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/breachrate-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/breachrate-com/vendors/breachrate-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/breachrate-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/breachrate-com/packages/breachrate-com-packages.yml
  title: ''
  type: SDKs
  url: packages/breachrate-com-packages.yml
- group: build
  href: https://artifacts.apis.io/breachrate-com/packages/breachrate-com-packages.yml
  title: ''
  type: Packages
  url: packages/breachrate-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://breachrate.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://breachrate.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://breachrate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://breachrate.com/privacy
- group: auth
  href: https://artifacts.apis.io/breachrate-com/security/breachrate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/breachrate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/breachrate-com/security/breachrate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breachrate-com-domain-security.yml
created: '2026-12-24'
description: BreachRate is an external security posture and breach-readiness rating service from the SlateRule suite. It runs a passive 0-to-950 scoring probe across seven underwriting pillars (TLS and certificate posture, HTTP security headers, email and domain authentication, DNS and edge hygiene, third-party script surface, exposure and leak surface, and archive drift stability) and pairs each live scan with a Security Time Machine that replays Common Crawl snapshots from 2013 through 2026 so engineering, underwriting and MSP teams can see how a domain's security headers, TLS and DMARC enforcement have drifted over time, generate stack-specific remediation snippets, and embed a verifiable rating badge.
image: https://breachrate.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at breachrate.com over HTTP; 1 tool listed.
  name: BreachRate MCP Server
  slug: breachrate-mcp
modified: '2026-12-24'
name: BreachRate
nav: Providers
network: true
overview: 'BreachRate publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Security Rating, Breach Readiness, External Exposure, Cyber Insurance, and TLS.


  The BreachRate catalog on APIs.io includes 1 Spectral governance ruleset.


  BreachRate''s developer surface includes CLI, pricing, and 25 more developer resources.'
plans:
- name: BreachRate Plans Pricing
  plan_count: 3
  slug: breachrate-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: BreachRate Rate Limits
  slug: breachrate-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: BreachRate API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: breachrate-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 27.3
    discoverability: 91.7
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BreachRate Authentication
  slug: breachrate-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BreachRate Domain Security
  slug: breachrate-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BreachRate Vulnerability Disclosure
  slug: breachrate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: compare-two-domains
  slug: breachrate-com-compare-two-domains
  url: https://artifacts.apis.io/breachrate-com/skills/breachrate-com-compare-two-domains.md
- name: embed-a-rating-badge
  slug: breachrate-com-embed-a-rating-badge
  url: https://artifacts.apis.io/breachrate-com/skills/breachrate-com-embed-a-rating-badge.md
- name: grade-a-domain
  slug: breachrate-com-grade-a-domain
  url: https://artifacts.apis.io/breachrate-com/skills/breachrate-com-grade-a-domain.md
slug: breachrate-com
tags:
- Security Rating
- Breach Readiness
- External Exposure
- Cyber Insurance
- TLS
- DMARC
- DNS Security
- Common Crawl
- Attack Surface
website: https://breachrate.com/
---
