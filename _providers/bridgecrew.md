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
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bridgecrewio/checkov/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bridgecrewio/checkov/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/bridgecrewio/checkov/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bridgecrewio/checkov/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bridgecrewio/checkov/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bridgecrewio/checkov/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/bridgecrew/security/bridgecrew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgecrew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bridgecrew.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bridgecrew.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://www.checkov.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.checkov.io/2.Basics/Installing%20Checkov.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bridgecrewio
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bridgecrewio/checkov
- group: start
  title: ''
  type: SignUp
  url: https://www.bridgecrew.cloud/
- group: build
  href: https://artifacts.apis.io/bridgecrew/packages/bridgecrew-packages.yml
  title: ''
  type: Packages
  url: packages/bridgecrew-packages.yml
- group: build
  href: https://artifacts.apis.io/bridgecrew/cli/bridgecrew-cli.yml
  title: ''
  type: CLI
  url: cli/bridgecrew-cli.yml
- group: operate
  href: https://artifacts.apis.io/bridgecrew/changelog/bridgecrew-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bridgecrew-changelog.yml
created: '2026-07-17'
description: Bridgecrew was a developer-first cloud security company that pioneered infrastructure-as-code (IaC) security by creating Checkov, the open-source static analysis scanner for Terraform, CloudFormation, Kubernetes, Helm, ARM, Serverless, and Dockerfile configurations. Founded in 2019 and backed by Battery Ventures, Bridgecrew shipped a SaaS platform that scanned IaC and connected cloud accounts for misconfigurations, enforced policy guardrails in CI/CD, and remediated findings through automated pull requests. Palo Alto Networks acquired Bridgecrew in March 2021 for roughly $156 million and folded the platform into Prisma Cloud (now the PANW Application Security offering). The standalone Bridgecrew developer API and docs.bridgecrew.io documentation have since been retired, while Checkov remains actively maintained open source under the bridgecrewio GitHub organization and the www.checkov.io docs site.
image: https://avatars.githubusercontent.com/u/48174253?v=4
layout: provider
modified: '2026-07-18'
name: Bridgecrew
nav: Providers
network: true
overview: 'Bridgecrew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Infrastructure as Code, and DevSecOps.


  Bridgecrew''s developer surface includes documentation, getting-started guide, signup flow, CLI, changelog, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 8.14
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 25.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bridgecrew/bridgecrew-2026-07-25T203814.png
security:
- kind: domain-security
  name: Bridgecrew Domain Security
  slug: bridgecrew-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bridgecrew
tags:
- Company
- Security
- Cloud Security
- Infrastructure as Code
- DevSecOps
- Static Analysis
- Terraform
- Checkov
- Open Source
website: https://www.bridgecrew.cloud/
---
