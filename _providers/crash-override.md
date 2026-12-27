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
    markdown_negotiation: true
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://crashoverride.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crashoverride.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://crashoverride.com/docs
- group: company
  title: ''
  type: Blog
  url: https://crashoverride.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crashappsec
- group: operate
  title: ''
  type: Support
  url: https://crashoverride.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crashoverride.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crashoverride.com/terms
- group: agent
  href: https://artifacts.apis.io/crash-override/well-known/crash-override-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crash-override-well-known.yml
- group: auth
  href: https://artifacts.apis.io/crash-override/well-known/crash-override-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crash-override-security.txt
- group: auth
  href: https://artifacts.apis.io/crash-override/security/crash-override-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crash-override-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crash-override/security/crash-override-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crash-override-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://crashoverride.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/crash-override/llms/crash-override-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crash-override-llms.txt
- group: commercial
  href: https://artifacts.apis.io/crash-override/terms/crash-override-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crash-override-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crash-override/privacy/crash-override-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crash-override-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crash-override/eligibility/crash-override-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crash-override-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crash-override/ai-preferences/crash-override-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crash-override-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crash-override/data-license/crash-override-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crash-override-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crashappsec/the-long-tail-of-done
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crashappsec/brand-visual
created: '2026-07-17'
description: 'Crash Override is a software supply chain security company building a control plane for software development in the agentic era. It monitors code from developers and AI coding agents, inspects builds across CI/CD systems (GitHub Actions, GitLab CI, CircleCI, Jenkins), cryptographically tags software artifacts, and tracks them from development through production. The company delivers its capabilities primarily through open-source tools — Chalk (code provenance tagging) and Ocular (Kubernetes-native software asset scanning orchestration) — plus a hosted control plane with enterprise SAML 2.0, OIDC, and SCIM support. Founded by Mark Curphey (founder of OWASP) and John Viega, and backed by GV, Syn Ventures, Bessemer Venture Partners, and Blackstone. Philosophy: "Tag. Track. Trust." No public REST API or OpenAPI specification is published at this time; this profile was enriched from the company''s public web, GitHub org, and security surface.'
image: https://crashoverride.com/logo-wordmark.avif
layout: provider
modified: '2026-07-18'
name: Crash Override
nav: Providers
network: true
overview: 'Crash Override is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Software Supply Chain, Application Security, and Provenance.


  Crash Override''s developer surface includes documentation, engineering blog, support, and 18 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 20.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crash-override/crash-override-2026-07-25T210640.png
security:
- kind: domain-security
  name: Crash Override Domain Security
  slug: crash-override-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crash Override Vulnerability Disclosure
  slug: crash-override-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: crash-override
tags:
- Company
- Cybersecurity
- Software Supply Chain
- Application Security
- Provenance
- DevSecOps
- Open Source
- Artifact Tracking
website: https://crashoverride.com/
---
