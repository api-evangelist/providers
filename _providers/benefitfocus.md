---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Benefitfocus offers APIs for benefits administration (private, not publicly documented).
  name: Benefitfocus API
  slug: benefitfocus-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/benefitfocus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.benefitfocus.com/security
- group: agent
  href: https://artifacts.apis.io/benefitfocus/llms/benefitfocus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benefitfocus-llms.txt
- group: agent
  href: https://artifacts.apis.io/benefitfocus/mcp/benefitfocus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/benefitfocus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benefitfocus/well-known/benefitfocus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benefitfocus-well-known.yml
- group: other
  href: https://artifacts.apis.io/benefitfocus/hosts/benefitfocus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benefitfocus-hosts.yml
- group: other
  href: https://artifacts.apis.io/benefitfocus/vendors/benefitfocus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benefitfocus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.benefitfocus.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.benefitfocus.com/resources/news/benefitfocus-named-finalist-2024-stevie-awards-sales-customer-service
- group: start
  title: ''
  type: Login
  url: https://www.benefitfocus.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.benefitfocus.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.benefitfocus.com/resources/blog/what-is-aca-reporting
- group: docs
  title: ''
  type: Documentation
  url: https://dev.benefitfocus.com/
- group: auth
  href: https://artifacts.apis.io/benefitfocus/security/benefitfocus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benefitfocus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benefitfocus/security/benefitfocus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benefitfocus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benefitfocus.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benefitfocus.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benefitfocus.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.benefitfocus.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benefitfocus
- group: commercial
  href: https://artifacts.apis.io/benefitfocus/terms/benefitfocus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benefitfocus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benefitfocus/privacy/benefitfocus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benefitfocus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benefitfocus/compliance/benefitfocus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/benefitfocus-compliance.yml
- group: other
  href: https://artifacts.apis.io/benefitfocus/eligibility/benefitfocus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benefitfocus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/benefitfocus/data-license/benefitfocus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benefitfocus-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Developer portal returns HTML but no machine-readable API specification.
  evidence:
  - status: 200
    url: https://dev.benefitfocus.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Benefitfocus provides cloud-based benefits administration software for employers and health plans, enabling data-driven management of health, dental, vision, and other employee benefits. Their platform simplifies enrollment, compliance, and reporting, helping organizations save time and money while improving employee outcomes.
image: https://www.benefitfocus.com/themes/custom/bfv1/assets/images/logo_benefitfocus.svg
layout: provider
mcp_servers:
- description: Remote MCP server at oneplace.benefitfocus.com.
  name: Benefitfocus MCP Server
  slug: benefitfocus-mcp-yml
modified: '2026-11-02'
name: Benefitfocus
nav: Providers
network: true
overview: 'Benefitfocus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits, Human Resources, Software-as-a-Service, and Healthcare.


  Benefitfocus'' developer surface includes engineering blog, documentation, support, and 22 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 70.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Benefitfocus Authentication
  slug: benefitfocus-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Benefitfocus Domain Security
  slug: benefitfocus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Benefitfocus Trust Center
  slug: benefitfocus-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: benefitfocus
tags:
- Company
- Benefits
- Human Resources
- Software-as-a-Service
- Healthcare
- Cloud
website: https://www.benefitfocus.com
---
