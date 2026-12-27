---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/docugrip-com/plans/docugrip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docugrip-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docugrip-com/changelog/docugrip-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docugrip-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/docugrip-com/conformance/docugrip-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docugrip-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docugrip-com/llms/docugrip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docugrip-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/docugrip-com/mcp/docugrip-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docugrip-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/docugrip-com/well-known/docugrip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docugrip-com-security.txt
- group: agent
  href: https://artifacts.apis.io/docugrip-com/well-known/docugrip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docugrip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/docugrip-com/hosts/docugrip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docugrip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/docugrip-com/vendors/docugrip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docugrip-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docugrip.com/terms
- group: operate
  title: ''
  type: Support
  url: https://docugrip.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://docugrip.com/status
- group: auth
  title: ''
  type: Security
  url: https://docugrip.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docugrip.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docugrip.com/pricing
- group: start
  title: ''
  type: Login
  url: https://docugrip.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docugrip.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docugrip.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://docugrip.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocuGrip
- group: auth
  href: https://artifacts.apis.io/docugrip-com/security/docugrip-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docugrip-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docugrip-com/security/docugrip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docugrip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docugrip.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docugrip/docugrip-claude-plugin
coverage:
  checked: '2026-11-05'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docugrip.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: DocuGrip provides an online PDF editor, converter, and e‑signature tool that lets users merge, split, compress, convert, edit and sign PDFs instantly. The service is free to start, guarantees files are never uploaded to a server, and offers a suite of PDF utilities in a single web‑based platform. It targets both casual users and professionals needing quick, secure PDF manipulation without installing software.
image: https://docugrip.com/icons/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at docugrip.com.
  name: DocuGrip MCP Server
  slug: docugrip-com-mcp-yml
modified: '2026-11-05'
name: DocuGrip
nav: Providers
network: true
overview: 'DocuGrip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PDF editor, PDF converter, E-Signature, Document Security, and OCR.


  DocuGrip''s developer surface includes changelog, support, pricing, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: DocuGrip Plans Pricing
  plan_count: 8
  slug: docugrip-com-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 31.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 68.3
    operational_transparency: 42.9
  previous_composite: 33.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DocuGrip Domain Security
  slug: docugrip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DocuGrip Vulnerability Disclosure
  slug: docugrip-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: docugrip-com
tags:
- PDF editor
- PDF converter
- E-Signature
- Document Security
- OCR
- PDF compression
- PDF redaction
website: https://docugrip.com/
---
