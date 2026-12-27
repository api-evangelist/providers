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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shortwave/plans/shortwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortwave-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/shortwave/security/shortwave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shortwave-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shortwave/security/shortwave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shortwave-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shortwave/security/shortwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortwave-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.shortwave.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/shortwave/well-known/shortwave-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shortwave-security.txt
- group: agent
  href: https://artifacts.apis.io/shortwave/well-known/shortwave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shortwave-well-known.yml
- group: design
  href: https://artifacts.apis.io/shortwave/conformance/shortwave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortwave-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.shortwave.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.shortwave.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.shortwave.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.shortwave.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shortwave.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.shortwave.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortwave.com/policies/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortwave.com/policies/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shortwave
- group: operate
  title: ''
  type: Support
  url: mailto:support@shortwave.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.shortwave.com/docs/guides/security/
- group: commercial
  href: https://artifacts.apis.io/shortwave/terms/shortwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shortwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shortwave/privacy/shortwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shortwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shortwave/compliance/shortwave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shortwave-compliance.yml
- group: other
  href: https://artifacts.apis.io/shortwave/eligibility/shortwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shortwave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shortwave/ai-preferences/shortwave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shortwave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shortwave/data-license/shortwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shortwave-data-license.yml
created: '2026-07-17'
description: Shortwave is an AI-native email client that upgrades an existing Gmail or Google Workspace account with a reimagined inbox, built by former members of Google's Inbox team and backed by Lightspeed Venture Partners. Its AI assistant drafts and triages email, its AI-powered search answers natural-language questions across your mailbox, and it connects to external tools as a Model Context Protocol (MCP) client — Shortwave consumes MCP tool calls rather than publishing a public developer REST API. Data is hosted on Google Cloud with AES-256 encryption at rest and TLS 1.2+ in transit, and the product undergoes annual CASA Tier 2 security audits, with SOC 2 Type II and GDPR compliance available on request.
image: https://www.shortwave.com/og-image.png
layout: provider
modified: '2026-07-21'
name: Shortwave
nav: Providers
network: true
overview: 'Shortwave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Client, Artificial Intelligence, and AI Assistant.


  Shortwave''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Shortwave Plans Pricing
  plan_count: 3
  slug: shortwave-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 31.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shortwave/shortwave-2026-09-02T155312.png
security:
- kind: domain-security
  name: Shortwave Domain Security
  slug: shortwave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shortwave Vulnerability Disclosure
  slug: shortwave-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Shortwave Trust Center
  slug: shortwave-trust-center
  summary_line: SOC 2, GDPR
slug: shortwave
tags:
- Company
- Email
- Email Client
- Artificial Intelligence
- AI Assistant
- Productivity
- MCP
- Gmail
- Google Workspace
- Collaboration
website: https://www.shortwave.com
---
