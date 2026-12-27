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
    mcp_server: verified
    mcp_tool_quality: quarter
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
  score: 9.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.anjuna.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anjuna.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anjuna.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anjuna.io/latest/nitro/latest/getting_started/first_steps.html
- group: company
  title: ''
  type: Blog
  url: https://www.anjuna.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.anjuna.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anjuna-security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.anjuna.io/latest/release-notes/index.html
- group: build
  href: https://artifacts.apis.io/anjuna/cli/anjuna-cli.yml
  title: ''
  type: CLI
  url: cli/anjuna-cli.yml
- group: build
  href: https://artifacts.apis.io/anjuna/packages/anjuna-packages.yml
  title: ''
  type: Packages
  url: packages/anjuna-packages.yml
- group: agent
  href: https://artifacts.apis.io/anjuna/llms/anjuna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anjuna-llms.txt
- group: agent
  href: https://artifacts.apis.io/anjuna/well-known/anjuna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anjuna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anjuna/security/anjuna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anjuna-domain-security.yml
created: '2026-07-17'
description: Anjuna Security provides a confidential-computing platform that lets organizations run existing applications inside hardware-based secure enclaves (Trusted Execution Environments) across AWS Nitro, AMD SEV, and Intel SGX without code changes, keeping data encrypted at rest, in transit, and in use. Its Seaglass platform, Policy Manager, Overwatch agentic-AI governance, and Northstar AI data clean room deliver hardware-rooted cryptographic attestation and policy-based access control for sensitive workloads and privacy-preserving AI. Anjuna is delivered as command-line runtime tooling and open-source attestation libraries rather than a public HTTP API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anjuna.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.anjuna.io over HTTP; 2 tools listed.
  name: Anjuna MCP Server
  slug: anjuna
modified: '2026-07-17'
name: Anjuna
nav: Providers
network: true
overview: 'Anjuna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Confidential Computing, Security, Cloud, and Encryption.


  Anjuna''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, CLI, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.18
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 46.5
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anjuna/anjuna-2026-07-25T200251.png
security:
- kind: domain-security
  name: Anjuna Domain Security
  slug: anjuna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anjuna
tags:
- Company
- Confidential Computing
- Security
- Cloud
- Encryption
- Trusted Execution Environment
- Attestation
- AI Governance
website: https://www.anjuna.io/
---
