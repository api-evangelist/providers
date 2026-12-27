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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.privado.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.privado.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.privado.ai/getting-started-with-privado/getting-started-with-privado
- group: operate
  title: ''
  type: Support
  url: https://help.privado.ai/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Privado-Inc
- group: company
  title: ''
  type: Blog
  url: https://www.privado.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.privado.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.privado.ai/about-privado/privacy
- group: agent
  href: https://artifacts.apis.io/privado/llms/privado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privado-llms.txt
- group: build
  href: https://artifacts.apis.io/privado/cli/privado-cli.yml
  title: ''
  type: CLI
  url: cli/privado-cli.yml
- group: build
  href: https://artifacts.apis.io/privado/packages/privado-packages.yml
  title: ''
  type: Packages
  url: packages/privado-packages.yml
- group: operate
  href: https://artifacts.apis.io/privado/changelog/privado-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/privado-changelog.yml
- group: auth
  href: https://artifacts.apis.io/privado/security/privado-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/privado-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/privado/security/privado-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/privado-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/privado/security/privado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privado-domain-security.yml
- group: other
  href: https://artifacts.apis.io/privado/privacy/privado-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/privado-privacy-policy.yml
created: '2026-07-17'
description: Privado (Privado.ai) is a privacy engineering and data-privacy compliance company that helps engineering and privacy teams build privacy-first products. Its flagship is an open-source static code-analysis scanner that detects personal-data flows in source code, finds data-security violations, and generates compliance artifacts such as RoPA and Google Play Store Data Safety reports. The scanner runs locally or in CI/CD (Docker-based) via the Privado CLI, and results can optionally sync to the Privado Cloud dashboard where products like Wren (an AI privacy analyst), Agentic Assessments, Dynamic Data Maps, Web Auditor, and App Auditor automate data mapping and privacy impact assessments. Privado is a DevSecOps / privacy-governance tool rather than a public REST API provider; its developer surface is the open-source scanner, the CLI, and the docs at docs.privado.ai. Backed by Insight Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/privado.png
layout: provider
modified: '2026-07-20'
name: Privado
nav: Providers
network: true
overview: 'Privado is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Privacy, Security, and DevSecOps.


  Privado''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, CLI, changelog, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 20.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 21.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/privado/privado-2026-09-02T152045.png
security:
- kind: domain-security
  name: Privado Domain Security
  slug: privado-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Privado Vulnerability Disclosure
  slug: privado-vulnerability-disclosure
  summary_line: contact published
slug: privado
tags:
- Company
- DevOps
- Privacy
- Security
- DevSecOps
- Code Scanning
- Static Analysis
- Compliance
- Governance
- Privacy Engineering
website: https://www.privado.ai/
---
