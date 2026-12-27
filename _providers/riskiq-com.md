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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.microsoft.com/en-us/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/en-us/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/en-us/privacy?icid=DSM_Footer_Company_Privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/pricing-overview
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.microsoft.com/
- group: build
  href: https://artifacts.apis.io/riskiq-com/cli/riskiq-com-cli.yml
  title: ''
  type: CLI
  url: cli/riskiq-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/riskiq-com/llms/riskiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskiq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/riskiq-com/hosts/riskiq-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riskiq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/riskiq-com/integrations/riskiq-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/riskiq-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/riskiq-com/packages/riskiq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/riskiq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/riskiq-com/packages/riskiq-com-packages.yml
  title: ''
  type: Packages
  url: packages/riskiq-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/riskiq-com/security/riskiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riskiq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passivetotal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RiskIQ
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.riskiq.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'RiskIQ was a San Francisco attack-surface management and Internet threat-intelligence company, maker of PassiveTotal (passive DNS, WHOIS, SSL certificate and host-pair data for mapping threat-actor infrastructure), the Illuminate reputation score and external attack-surface discovery, all exposed to customers through REST APIs and first-party Python libraries. RiskIQ was absorbed into Microsoft: www.riskiq.com now 301-redirects to the Microsoft Defender Threat Intelligence product page, the former PassiveTotal API host api.passivetotal.org answers 404, and the capability continues as Microsoft Defender Threat Intelligence and Defender External Attack Surface Management, whose threat-intelligence APIs are served through Microsoft Graph (see the microsoft-graph record).'
layout: provider
modified: '2026-12-23'
name: RiskIQ
nav: Providers
network: true
overview: 'RiskIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Threat Intelligence, Attack Surface Management, and Passive DNS.


  RiskIQ''s developer surface includes support, pricing, getting-started guide, documentation, CLI, and 15 more developer resources.'
plans:
- name: RiskIQ Plans Pricing
  plan_count: 0
  slug: riskiq-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 46.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RiskIQ Domain Security
  slug: riskiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: riskiq-com
tags:
- Company
- Security
- Threat Intelligence
- Attack Surface Management
- Passive DNS
- Acquired
website: https://www.riskiq.com/
---
