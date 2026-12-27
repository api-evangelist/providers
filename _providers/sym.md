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
- group: company
  title: ''
  type: Blog
  url: https://symops.com/blog/
- group: company
  title: ''
  type: Website
  url: https://symops.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.symops.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://www.symops.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://sdk.docs.symops.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/symopsio
- group: operate
  title: ''
  type: Support
  url: mailto:support@symops.com
- group: operate
  href: https://artifacts.apis.io/sym/changelog/sym-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sym-changelog.yml
- group: build
  href: https://artifacts.apis.io/sym/packages/sym-packages.yml
  title: ''
  type: Packages
  url: packages/sym-packages.yml
- group: build
  href: https://artifacts.apis.io/sym/packages/sym-packages.yml
  title: ''
  type: SDKs
  url: packages/sym-packages.yml
- group: build
  href: https://artifacts.apis.io/sym/cli/sym-cli.yml
  title: ''
  type: CLI
  url: cli/sym-cli.yml
- group: auth
  href: https://artifacts.apis.io/sym/security/sym-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sym-domain-security.yml
created: '2026-07-17'
description: 'Sym was a developer-first authorization and access-management platform for platform, security, and infrastructure engineering teams. Rather than a REST API, Sym exposes its control plane as infrastructure-as-code: teams declare access flows, environments, targets, and user-facing fields with the Sym Terraform provider, customize runtime behavior with the Python SDK (hooks and reducers in impl.py), and operate the platform with the symflow CLI. It automated context-based, time-bound access requests and approvals across AWS (IAM, SSO), Okta, GCP, Jira, Slack, and other targets with centralized governance embedded in an organization''s existing SDLC. The Sym product is now largely wound down — the docs root is sunset and most source repositories under github.com/symopsio are archived — but its published packages, Terraform provider, and changelog remain available.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sym.png
layout: provider
modified: '2026-10-06'
name: Sym
nav: Providers
network: true
overview: 'Sym is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Authorization, Identity and Access Management, and Identity.


  Sym''s developer surface includes engineering blog, documentation, getting-started guide, API reference, support, changelog, CLI, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sym/sym-2026-09-02T161440.png
security:
- kind: domain-security
  name: Sym Domain Security
  slug: sym-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sym
tags:
- Company
- Cybersecurity
- Authorization
- Identity and Access Management
- Identity
- Infrastructure
- Terraform
- Developer Tools
website: https://symops.com
---
