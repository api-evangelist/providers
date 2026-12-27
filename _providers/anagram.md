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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/anagram/security/anagram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anagram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anagramsecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.anagramsecurity.com/insights
- group: start
  title: ''
  type: Login
  url: https://app.anagramsecurity.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@anagramsecurity.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anagramsecurity.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anagramsecurity.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anagramsecurity/
- group: commercial
  href: https://artifacts.apis.io/anagram/terms/anagram-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anagram-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anagram/privacy/anagram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anagram-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anagram/eligibility/anagram-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anagram-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anagram/ai-preferences/anagram-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anagram-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anagram/data-license/anagram-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anagram-data-license.yml
created: '2026-07-17'
description: 'Anagram (operated by Enigma Analytics, Inc.) is a security-awareness and human-risk training platform for enterprises, positioned in the defense and government sector and backed by General Catalyst. The product replaces check-the-box compliance training with engaging, gamified experiences proven to change risky behavior: role- and geography-adaptive phishing simulations (Smart Phishing), developer-designed secure-coding challenges for engineering teams, and a real-time AI coaching layer (Anagram Agent). Anagram is not currently a public API provider — this profile captures the company identity, product surface, and public web properties for the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anagram.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anagramsecurity.com over HTTP.
  name: Anagram MCP Server
  slug: anagram
modified: '2026-07-17'
name: Anagram
nav: Providers
network: true
overview: 'Anagram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense Government, Security, Security Awareness Training, and Human Risk Management.


  Anagram''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anagram/anagram-2026-07-25T200147.png
security:
- kind: domain-security
  name: Anagram Domain Security
  slug: anagram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anagram
tags:
- Company
- Defense Government
- Security
- Security Awareness Training
- Human Risk Management
- Phishing Simulation
- Secure Coding
- Cybersecurity
website: https://www.anagramsecurity.com/
---
