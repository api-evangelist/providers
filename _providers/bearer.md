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
artifact_total: 1
common:
- group: other
  title: Cycode
  type: ParentCompany
  url: https://apis.io/providers/cycode/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Bearer/bearer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Bearer/bearer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Bearer/bearer/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Bearer/bearer/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Bearer/bearer/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://www.bearer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bearer.com/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.bearer.com/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bearer.com/reference/commands/
- group: company
  title: ''
  type: Blog
  url: https://www.bearer.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bearer
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Bearer/bearer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cycode.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cycode.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/bearer/cli/bearer-cli.yml
  title: ''
  type: CLI
  url: cli/bearer-cli.yml
- group: build
  href: https://artifacts.apis.io/bearer/packages/bearer-packages.yml
  title: ''
  type: Packages
  url: packages/bearer-packages.yml
- group: operate
  href: https://artifacts.apis.io/bearer/changelog/bearer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bearer-changelog.yml
- group: design
  href: https://artifacts.apis.io/bearer/lifecycle/bearer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bearer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bearer/conformance/bearer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bearer-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bearer/security/bearer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bearer-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bearer/llms/bearer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bearer-llms.txt
created: '2026-07-17'
description: Bearer is a developer-first static application security testing (SAST) platform whose open-source CLI (written in Go, Elastic License 2.0) scans source code and analyzes data flows to discover, filter, and prioritize security and privacy risks. It detects OWASP Top 10 and CWE Top 25 vulnerabilities, tracks sensitive data (PII/PHI) across a codebase, and produces GDPR / DPIA / PIA privacy reports. Bearer supports Go, Python, PHP, JavaScript, TypeScript, Ruby, and Java, and integrates into CI/CD via SARIF, GitLab SAST, and reviewdog output formats. The company's commercial platform was acquired by Cycode in 2024; the Bearer CLI remains open source. Bearer surfaced in the API Evangelist network as a portfolio company of Partech and Point Nine and has been enriched from its public docs, GitHub org, and live domain probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bearer.png
layout: provider
modified: '2026-07-18'
name: Bearer
nav: Providers
network: true
overview: 'Bearer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure Saas, Application Security, Static Analysis, and SAST.


  Bearer''s developer surface includes documentation, quickstart, API reference, engineering blog, CLI, changelog, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bearer/bearer-2026-07-25T202543.png
security:
- kind: domain-security
  name: Bearer Domain Security
  slug: bearer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bearer
tags:
- Company
- Infrastructure Saas
- Application Security
- Static Analysis
- SAST
- Code Security
- Privacy
- Developer Tools
- CLI
website: https://www.bearer.com/
---
