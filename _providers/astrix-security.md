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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: auth
  href: https://artifacts.apis.io/astrix-security/security/astrix-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrix-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astrix.security/
- group: other
  title: ''
  type: Product
  url: https://astrix.security/product/
- group: company
  title: ''
  type: Blog
  url: https://astrix.security/learn/blog/
- group: operate
  title: ''
  type: Support
  url: https://astrix.security/contact-us/
- group: company
  title: ''
  type: About
  url: https://astrix.security/company/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrix.security/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrix.security/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/astrix-security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/astrix-security/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AstrixSecurity/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@astrix-security
- group: auth
  title: SOC 2 Type 2
  type: Compliance
  url: https://www.prnewswire.com/news-releases/astrix-security-achieves-soc-2-type-2-certification-five-months-after-emerging-from-stealth-301595305.html
- group: design
  href: https://artifacts.apis.io/astrix-security/conformance/astrix-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrix-security-conformance.yml
- group: build
  href: https://artifacts.apis.io/astrix-security/packages/astrix-security-packages.yml
  title: ''
  type: Packages
  url: packages/astrix-security-packages.yml
- group: agent
  href: https://artifacts.apis.io/astrix-security/llms/astrix-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrix-security-llms.txt
- group: commercial
  href: https://artifacts.apis.io/astrix-security/terms/astrix-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrix-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrix-security/privacy/astrix-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrix-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrix-security/compliance/astrix-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/astrix-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/astrix-security/eligibility/astrix-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrix-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astrix-security/ai-preferences/astrix-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astrix-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/astrix-security/data-license/astrix-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astrix-security-data-license.yml
created: '2026-07-17'
description: Astrix Security is a cybersecurity company providing identity security for AI agents and non-human identities (NHIs) — the API keys, OAuth apps, service accounts, SSH keys, and MCP servers that fall outside traditional human IAM. Its platform lets enterprises discover a real-time inventory of every AI agent and NHI with business and risk context, secure them by remediating excessive privileges, misconfigurations, and abnormal or malicious activity, and deploy agentic AI safely via an Agent Control Plane that provisions short-lived, tightly scoped credentials. Founded by Alon Jackson and Idan Gour and headquartered in Boston, Astrix is backed by CRV, Bessemer Venture Partners, Menlo Ventures, F2, and Anthropic. The company was acquired by Cisco and ended standalone sales of new licenses effective June 30, 2026.
image: https://astrix.security/wp-content/uploads/2026/06/logo-astrix-cisco.svg
layout: provider
mcp_servers:
- description: Remote MCP server at astrix.security over HTTP.
  name: Astrix Security MCP Server
  slug: astrix-security
modified: '2026-07-18'
name: Astrix Security
nav: Providers
network: true
overview: 'Astrix Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Non-Human Identity, Identity and Access Management, and AI Agents.


  Astrix Security''s developer surface includes engineering blog, support, YouTube channel, and 20 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrix-security/astrix-security-2026-07-25T201514.png
security:
- kind: domain-security
  name: Astrix Security Domain Security
  slug: astrix-security-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: astrix-security
tags:
- Company
- Security
- Non-Human Identity
- Identity and Access Management
- AI Agents
- Cybersecurity
website: https://astrix.security/
---
