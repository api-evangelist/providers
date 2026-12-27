---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Valtix Alerts Webhooks
  slug: valtix-alerts-webhooks
common:
- group: other
  href: https://artifacts.apis.io/valtix/hosts/valtix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valtix-hosts.yml
- group: build
  href: https://artifacts.apis.io/valtix/integrations/valtix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/valtix-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/valtix/vendors/valtix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valtix-vendors.yml
- group: build
  href: https://artifacts.apis.io/valtix/packages/valtix-packages.yml
  title: ''
  type: SDKs
  url: packages/valtix-packages.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: auth
  href: https://artifacts.apis.io/valtix/security/valtix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valtix-domain-security.yml
- group: company
  title: Website (redirects to Cisco acquisition page)
  type: Website
  url: https://www.valtix.com
- group: docs
  title: Valtix Documentation
  type: Documentation
  url: https://docs.valtix.com/
- group: start
  title: Valtix User Guide
  type: GettingStarted
  url: https://docs.valtix.com/tutorials/overview
- group: operate
  title: Valtix FAQ
  type: Support
  url: https://docs.valtix.com/faq/faq/
- group: build
  title: Valtix GitHub Organization
  type: GitHubOrganization
  url: https://github.com/valtix-security
- group: operate
  title: Valtix Release Notes
  type: ChangeLog
  url: https://docs.valtix.com/releases/overview/
- group: operate
  href: https://artifacts.apis.io/valtix/changelog/valtix-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/valtix-changelog.yml
- group: design
  href: https://artifacts.apis.io/valtix/lifecycle/valtix-lifecycle.yml
  title: Lifecycle artifact
  type: Lifecycle
  url: lifecycle/valtix-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/valtix/packages/valtix-packages.yml
  title: Packages artifact (Terraform provider + modules)
  type: Packages
  url: packages/valtix-packages.yml
- group: auth
  href: https://artifacts.apis.io/valtix/authentication/valtix-authentication.yml
  title: Authentication artifact (Controller API key, roles, SSO/MFA)
  type: Authentication
  url: authentication/valtix-authentication.yml
- group: design
  href: https://artifacts.apis.io/valtix/asyncapi/valtix-alerts-webhooks.yml
  title: Alert webhook destinations artifact
  type: Webhooks
  url: asyncapi/valtix-alerts-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/valtix/llms/valtix-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/valtix-llms.txt
coverage:
  checked: '2026-11-25'
  detail: Valtix (now Cisco Multicloud Defense) publishes only MkDocs prose docs at docs.valtix.com and a Terraform provider; no OpenAPI, llms.txt or MCP is served, and www.valtix.com redirects to a Cisco acquisition page.
  evidence:
  - status: 200
    url: https://docs.valtix.com/
  - status: 404
    url: https://docs.valtix.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Valtix is a multicloud network security platform delivering agentless, cloud-native firewalling — ingress WAF/IDS/IPS, egress TLS decryption and exfiltration prevention, and east-west inspection — across AWS, Azure, GCP, and OCI, driven by continuous cloud asset discovery and tag-based dynamic policy. Founded in 2018 and acquired by Cisco in 2023, the product is sold today as Cisco Multicloud Defense; the Valtix documentation site and the verified Terraform provider (valtix-security/valtix) remain live and actively maintained under the Valtix name, while the standalone website and commercial pages redirect to Cisco.
image: https://avatars.githubusercontent.com/valtix-security
layout: provider
modified: '2026-08-19'
name: Valtix
nav: Providers
network: true
overview: 'Valtix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Network Security, and Multi-Cloud.


  The Valtix catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Valtix''s developer surface includes documentation, getting-started guide, support, changelog, authentication, and 13 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 27.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 26.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valtix/valtix-2026-09-02T165339.png
security:
- kind: authentication
  name: Valtix Authentication
  slug: valtix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Valtix Domain Security
  slug: valtix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: valtix
tags:
- Company
- Security
- Cloud Security
- Network Security
- Multi-Cloud
- Firewall
- Terraform
website: https://www.valtix.com
---
