---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 274
  human_in_the_loop: 4
  name: GrowthBook Agentic Access
  operation_count: 421
  slug: growthbook-agentic-access
  summary_line: 421 operations · 274 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The AnalyticsExplorations API from GrowthBook — 3 operation(s) for analyticsexplorations.
  name: GrowthBook AnalyticsExplorations API
  slug: growthbook-analyticsexplorations-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Archetypes allow you to simulate the result of targeting rules on pre-set user attributes
  name: GrowthBook Archetypes API
  slug: growthbook-archetypes-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Used when targeting feature flags and experiments.
  name: GrowthBook Attributes API
  slug: growthbook-attributes-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Intended for use with our code reference CI utility, [`gb-find-code-refs`](https://github.com/growthbook/gb-find-code-refs).
  name: GrowthBook Code References API
  slug: growthbook-code-references-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Dashboards API from GrowthBook — 3 operation(s) for dashboards.
  name: GrowthBook Dashboards API
  slug: growthbook-dashboards-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: How GrowthBook connects and queries your data, including cached database schema metadata (information schemas) for tables and columns.
  name: GrowthBook Data Sources API
  slug: growthbook-data-sources-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Dimensions used during experiment analysis
  name: GrowthBook Dimensions API
  slug: growthbook-dimensions-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: GrowthBook comes with one environment by default (production), but you can add as many as you need. When used with feature flags, you can enable/disable feature flags on a per-environment basis.
  name: GrowthBook Environments API
  slug: growthbook-environments-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Experiments (A/B Tests)
  name: GrowthBook Experiments API
  slug: growthbook-experiments-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Fact Metrics are metrics built on top of Fact Table definitions
  name: GrowthBook Fact Metrics API
  slug: growthbook-fact-metrics-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Fact Tables describe the shape of your data warehouse tables
  name: GrowthBook Fact Tables API
  slug: growthbook-fact-tables-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Draft revisions for feature flags, including rules, scheduling, and approval workflows. **These are v1 endpoints.** New integrations should use the v2 Feature Revisions endpoints.
  name: GrowthBook Feature Revisions API
  slug: growthbook-feature-revisions-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Draft revisions for feature flags, including rules, scheduling, and approval workflows. Revision `rules` is a flat array with per-rule scope fields.
  name: GrowthBook Feature Revisions V2 API
  slug: growthbook-feature-revisions-v2-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Control your feature flags programatically. **These are v1 endpoints.** New integrations should use the v2 Feature Flags endpoints, which expose a unified per-rule environment scope instead of per-env
  name: GrowthBook Features API
  slug: growthbook-features-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Control your feature flags programatically. Rules are returned as a unified top-level array; each rule carries `allEnvironments` / `environments` scope fields instead of being bucketed by environment.
  name: GrowthBook Features V2 API
  slug: growthbook-features-v2-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Members are users who have been invited to an organization.
  name: GrowthBook Members API
  slug: growthbook-members-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Metrics used as goals and guardrails for experiments
  name: GrowthBook Metrics API
  slug: growthbook-metrics-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Namespaces partition your user population into buckets so that experiments using the same hash attribute do not overlap unintentionally. Each namespace defines a 0–1 range and individual experiments c
  name: GrowthBook Namespaces API
  slug: growthbook-namespaces-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Organizations are used for multi-org deployments where different teams can run their own isolated feature flags and experiments. These endpoints are only via a super-admin's Personal Access Token.
  name: GrowthBook Organizations API
  slug: growthbook-organizations-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Projects are used to organize your feature flags and experiments
  name: GrowthBook Projects API
  slug: growthbook-projects-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Retrieve queries used in experiments to calculate results.
  name: GrowthBook Queries API
  slug: growthbook-queries-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Multi-step rollout schedules that gradually ramp feature rule changes over time, with support for interval, approval, and scheduled triggers.
  name: GrowthBook Ramp Schedules API
  slug: growthbook-ramp-schedules-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Reusable step configurations for ramp schedules.
  name: GrowthBook RampScheduleTemplates API
  slug: growthbook-rampscheduletemplates-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Defined sets of attribute values which can be used with feature rules for targeting features at particular users.
  name: GrowthBook Saved Groups API
  slug: growthbook-saved-groups-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Client keys and settings for connecting SDKs to a GrowthBook instance
  name: GrowthBook SDK Connections API
  slug: growthbook-sdk-connections-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Sdk Payload API from GrowthBook — 1 operation(s) for sdk payload.
  name: GrowthBook Sdk Payload API
  slug: growthbook-sdk-payload-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Segments used during experiment analysis
  name: GrowthBook Segments API
  slug: growthbook-segments-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Get the organization settings.
  name: GrowthBook Settings API
  slug: growthbook-settings-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Experiment Snapshots (the individual updates of an experiment)
  name: GrowthBook Snapshots API
  slug: growthbook-snapshots-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Teams API from GrowthBook — 3 operation(s) for teams.
  name: GrowthBook Teams API
  slug: growthbook-teams-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Transform Copy API from GrowthBook — 1 operation(s) for transform copy.
  name: GrowthBook Transform Copy API
  slug: growthbook-transform-copy-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Usage information for metrics in experiments.
  name: GrowthBook Usage API
  slug: growthbook-usage-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Groups of visual changes made by the visual editor to a single page
  name: GrowthBook Visual Changesets API
  slug: growthbook-visual-changesets-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The AutoRuns API from GrowthBook — 3 operation(s) for autoruns.
  name: GrowthBook Auto Runs API
  slug: growthbook-autoruns-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Draft revisions for configs, including value and schema edits, schema import (JSON Schema / TypeScript / inferred), ap'
  name: GrowthBook Config Revisions API
  slug: growthbook-config-revisions-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Reusable, typed, inheritable JSON objects referenced from feature flag values as `@config:key`. A config carries a fie'
  name: GrowthBook Configs API
  slug: growthbook-configs-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Draft revisions for constants, including pending changes, approvals, and lifecycle (publish, discard, revert). Pass `v'
  name: GrowthBook Constant Revisions API
  slug: growthbook-constant-revisions-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Reusable named values referenced from feature flag values as `@const:key` and resolved into the SDK payload at build t'
  name: GrowthBook Constants API
  slug: growthbook-constants-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The ContextualBanditQueries API from GrowthBook — 2 operation(s) for contextualbanditqueries.
  name: GrowthBook Contextual Bandit Queries API
  slug: growthbook-contextualbanditqueries-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The ContextualBandits API from GrowthBook — 15 operation(s) for contextualbandits.
  name: GrowthBook Contextual Bandits API
  slug: growthbook-contextualbandits-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: 'Sandboxed JavaScript validation hooks that run when features, configs, or their revisions are saved or published. Throwing an Error blocks the save; `addWarning(msg)` raises a soft warning. Hooks are '
  name: GrowthBook Custom Hooks API
  slug: growthbook-custom-hooks-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Hold a share of traffic out of all experiments to measure their combined effect.
  name: GrowthBook Holdouts API
  slug: growthbook-holdouts-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Saved learnings captured across experiments, including AI-discovered patterns.
  name: GrowthBook Learnings API
  slug: growthbook-learnings-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Server metadata, including the running build's version and commit for version-skew checks.
  name: GrowthBook Meta API
  slug: growthbook-meta-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Populations define a set of units by the steps they must complete, such as appearing in a fact table. Populations are '
  name: GrowthBook Populations API
  slug: growthbook-populations-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: '**Beta** — these endpoints are new and may change in backwards-incompatible ways. Coordinated multi-entity publishing: publish a set of revisions across Feature Flags, Saved Groups, configs, and const'
  name: GrowthBook Releases API
  slug: growthbook-releases-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Custom analysis reports built on top of experiment snapshots. Reports let you re-run analysis with different metrics, date ranges, stats engines, and other settings without modifying the underlying ex
  name: GrowthBook Reports API
  slug: growthbook-reports-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: Draft revisions for saved groups, including pending changes, approvals, and lifecycle (publish, discard, revert). Most callers can interact with these endpoints via shorthand actions (`/items/add`, `/
  name: GrowthBook Saved Group Revisions API
  slug: growthbook-saved-group-revisions-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Custom Fields API from GrowthBook, for custom fields.
  name: GrowthBook Custom Fields API
  slug: growthbook-custom-fields-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Experiment Templates API from GrowthBook, for experiment templates.
  name: GrowthBook Experiment Templates API
  slug: growthbook-experiment-templates-api
- baseURL: https://api.growthbook.io/api
  baseurl_source: declared
  description: The Metric Groups API from GrowthBook, for metric groups.
  name: GrowthBook Metric Groups API
  slug: growthbook-metric-groups-api
artifact_total: 210
collections:
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations API
  slug: open-growthbook-analyticsexplorations-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations archetypes API
  slug: open-growthbook-archetypes-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations attributes API
  slug: open-growthbook-attributes-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations code-references API
  slug: open-growthbook-code-references-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations CustomFields API
  slug: open-growthbook-customfields-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations Dashboards API
  slug: open-growthbook-dashboards-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations data-sources API
  slug: open-growthbook-data-sources-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations dimensions API
  slug: open-growthbook-dimensions-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations environments API
  slug: open-growthbook-environments-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations experiments API
  slug: open-growthbook-experiments-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations ExperimentTemplates API
  slug: open-growthbook-experimenttemplates-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations fact-metrics API
  slug: open-growthbook-fact-metrics-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations fact-tables API
  slug: open-growthbook-fact-tables-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations feature-revisions API
  slug: open-growthbook-feature-revisions-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations feature-revisions-v2 API
  slug: open-growthbook-feature-revisions-v2-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations features API
  slug: open-growthbook-features-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations features-v2 API
  slug: open-growthbook-features-v2-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations members API
  slug: open-growthbook-members-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations MetricGroups API
  slug: open-growthbook-metricgroups-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations metrics API
  slug: open-growthbook-metrics-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations namespaces API
  slug: open-growthbook-namespaces-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations organizations API
  slug: open-growthbook-organizations-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations projects API
  slug: open-growthbook-projects-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations queries API
  slug: open-growthbook-queries-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations ramp-schedules API
  slug: open-growthbook-ramp-schedules-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations RampScheduleTemplates API
  slug: open-growthbook-rampscheduletemplates-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations saved-groups API
  slug: open-growthbook-saved-groups-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations sdk-connections API
  slug: open-growthbook-sdk-connections-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations Sdk Payload API
  slug: open-growthbook-sdk-payload-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations segments API
  slug: open-growthbook-segments-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations settings API
  slug: open-growthbook-settings-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations snapshots API
  slug: open-growthbook-snapshots-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations Teams API
  slug: open-growthbook-teams-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations Transform Copy API
  slug: open-growthbook-transform-copy-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations usage API
  slug: open-growthbook-usage-api
- collection_type: open
  name: GrowthBook REST AnalyticsExplorations visual-changesets API
  slug: open-growthbook-visual-changesets-api
common:
- group: design
  href: https://artifacts.apis.io/growthbook/rules/growthbook-rules.yml
  title: ''
  type: Spectral
  url: rules/growthbook-rules.yml
- group: design
  href: https://artifacts.apis.io/growthbook/json-ld/growthbook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/growthbook-context.jsonld
- group: design
  href: https://artifacts.apis.io/growthbook/vocabulary/growthbook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/growthbook-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/growthbook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/growthbook/data-model/growthbook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growthbook-data-model.yml
- group: design
  href: https://artifacts.apis.io/growthbook/conventions/growthbook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growthbook-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.growthbook.io/platform/security
- group: design
  href: https://artifacts.apis.io/growthbook/errors/growthbook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growthbook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/growthbook/conformance/growthbook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growthbook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/growthbook/llms/growthbook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthbook-llms.txt
- group: other
  href: https://artifacts.apis.io/growthbook/a2a/growthbook-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/growthbook-a2a.yml
- group: agent
  href: https://artifacts.apis.io/growthbook/mcp/growthbook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/growthbook-mcp.yml
- group: agent
  href: https://artifacts.apis.io/growthbook/well-known/growthbook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growthbook-well-known.yml
- group: other
  href: https://artifacts.apis.io/growthbook/hosts/growthbook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growthbook-hosts.yml
- group: build
  href: https://artifacts.apis.io/growthbook/integrations/growthbook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/growthbook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/growthbook/vendors/growthbook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growthbook-vendors.yml
- group: build
  href: https://artifacts.apis.io/growthbook/packages/growthbook-packages.yml
  title: ''
  type: SDKs
  url: packages/growthbook-packages.yml
- group: build
  href: https://artifacts.apis.io/growthbook/packages/growthbook-packages.yml
  title: ''
  type: Packages
  url: packages/growthbook-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.growthbook.io/support
- group: auth
  title: ''
  type: Security
  url: https://www.growthbook.io/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.growthbook.io/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.growthbook.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.growthbook.io/tags/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.growthbook.io/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.growthbook.io/tags/releases
- group: other
  href: https://artifacts.apis.io/growthbook/capabilities/growthbook-capability-edges.yml
  title: GrowthBook Business Capability Map
  type: CapabilityMap
  url: capabilities/growthbook-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/growthbook/agentic-access/growthbook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growthbook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/growthbook/security/growthbook-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/growthbook-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/growthbook/security/growthbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthbook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/growthbook/authentication/growthbook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growthbook-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/growthbook
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/growthbook
- group: company
  title: ''
  type: Website
  url: https://www.growthbook.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.growthbook.io/api
- group: commercial
  href: https://artifacts.apis.io/growthbook/plans/growthbook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthbook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/growthbook/rate-limits/growthbook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/growthbook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/growthbook/finops/growthbook-finops.yml
  title: ''
  type: FinOps
  url: finops/growthbook-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.growthbook.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.growthbook.io/blog
- group: other
  href: https://artifacts.apis.io/growthbook/compliance/growthbook-compliance.yml
  title: ''
  type: Attestations
  url: compliance/growthbook-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/growthbook/skills
coverage:
  checked: '2026-12-09'
  detail: API spec endpoint requires authentication (401 Unauthorized).
  evidence:
  - status: 401
    url: https://api.growthbook.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-08'
description: GrowthBook is an open source feature flagging and experimentation platform with a warehouse-native statistics engine. It enables product teams to ship features confidently by allowing them to run A/B tests, target releases, and analyze results using data they own. The platform offers a robust API for managing flags, experiments, and metrics, and integrates with modern data warehouses for real‑time analytics.
finops:
- has_sources: true
  method: generated
  name: GrowthBook Finops
  primary_unit: ''
  service_category: A/B Testing
  slug: growthbook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/growthbook.png
json_schemas:
- name: AggregatedFactTable
  property_count: 10
  slug: growthbook-aggregated-fact-table
- name: AggregatedTableRun
  property_count: 12
  slug: growthbook-aggregated-table-run
- name: AggregatedTableRunSummary
  property_count: 9
  slug: growthbook-aggregated-table-run-summary
- name: AnalyticsExploration
  property_count: 10
  slug: growthbook-analytics-exploration
- name: approvalFlows
  property_count: 1
  slug: growthbook-approval-flows
- name: Archetype
  property_count: 11
  slug: growthbook-archetype
- name: artifacts
  property_count: 8
  slug: growthbook-artifacts
- name: Attribute
  property_count: 10
  slug: growthbook-attribute
- name: AutoRun
  property_count: 13
  slug: growthbook-auto-run
- name: bypassedGates
  property_count: 3
  slug: growthbook-bypassed-gates
- name: checklistItems
  property_count: 6
  slug: growthbook-checklist-items
- name: checks
  property_count: 3
  slug: growthbook-checks
- name: CodeRef
  property_count: 7
  slug: growthbook-code-ref
- name: columns
  property_count: 3
  slug: growthbook-columns
- name: ConfigRevision
  property_count: 27
  slug: growthbook-config-revision
- name: ConfigSchemaSource
  property_count: 0
  slug: growthbook-config-schema-source
- name: ConfigSchemaWarning
  property_count: 3
  slug: growthbook-config-schema-warning
- name: Config
  property_count: 23
  slug: growthbook-config
- name: Confirmation
  property_count: 8
  slug: growthbook-confirmation
- name: conflicts
  property_count: 6
  slug: growthbook-conflicts
- name: ConstantRevisionRef
  property_count: 3
  slug: growthbook-constant-revision-ref
- name: ConstantRevision
  property_count: 27
  slug: growthbook-constant-revision
- name: Constant
  property_count: 13
  slug: growthbook-constant
- name: constants
  property_count: 4
  slug: growthbook-constants
- name: ContextualBanditQuery
  property_count: 11
  slug: growthbook-contextual-bandit-query
- name: ContextualBandit
  property_count: 44
  slug: growthbook-contextual-bandit
- name: currentLeafWeights
  property_count: 3
  slug: growthbook-current-leaf-weights
- name: CustomField
  property_count: 15
  slug: growthbook-custom-field
- name: CustomHook
  property_count: 13
  slug: growthbook-custom-hook
- name: Dashboard
  property_count: 23
  slug: growthbook-dashboard
- name: DataSource
  property_count: 12
  slug: growthbook-data-source
- name: Dimension
  property_count: 11
  slug: growthbook-dimension
- name: drift
  property_count: 2
  slug: growthbook-drift
- name: endActions
  property_count: 3
  slug: growthbook-end-actions
- name: Environment
  property_count: 6
  slug: growthbook-environment
- name: EventUser
  property_count: 7
  slug: growthbook-event-user
- name: events
  property_count: 6
  slug: growthbook-events
- name: ExperimentResults
  property_count: 10
  slug: growthbook-experiment-results
- name: Experiment_Rule
  property_count: 11
  slug: growthbook-experiment-rule
- name: Experiment
  property_count: 44
  slug: growthbook-experiment
- name: ExperimentTemplate
  property_count: 27
  slug: growthbook-experiment-template
- name: ExperimentWithEnhancedStatus
  property_count: 45
  slug: growthbook-experiment-with-enhanced-status
- name: FactMetric
  property_count: 32
  slug: growthbook-fact-metric
- name: FactTableColumnInput
  property_count: 14
  slug: growthbook-fact-table-column-input
- name: FactTableColumn
  property_count: 19
  slug: growthbook-fact-table-column
- name: FactTable
  property_count: 22
  slug: growthbook-fact-table
- name: featureDraftPublishFailures
  property_count: 3
  slug: growthbook-feature-draft-publish-failures
- name: FeatureRevisionRef
  property_count: 3
  slug: growthbook-feature-revision-ref
- name: FeatureRevisionV1
  property_count: 17
  slug: growthbook-feature-revision-v1
- name: FeatureRevisionV2
  property_count: 29
  slug: growthbook-feature-revision-v2
- name: FeatureV1
  property_count: 20
  slug: growthbook-feature-v1
- name: FeatureV2
  property_count: 20
  slug: growthbook-feature-v2
- name: FeatureWithRevisionsV1
  property_count: 21
  slug: growthbook-feature-with-revisions-v1
- name: FeatureWithRevisionsV2
  property_count: 21
  slug: growthbook-feature-with-revisions-v2
- name: features
  property_count: 0
  slug: growthbook-features
- name: gates
  property_count: 9
  slug: growthbook-gates
- name: healthSummary
  property_count: 7
  slug: growthbook-health-summary
- name: Holdout
  property_count: 33
  slug: growthbook-holdout
- name: implementations
  property_count: 14
  slug: growthbook-implementations
- name: InformationSchema
  property_count: 7
  slug: growthbook-information-schema
- name: InformationSchemaTable
  property_count: 10
  slug: growthbook-information-schema-table
- name: Learning
  property_count: 14
  slug: growthbook-learning
- name: learnings
  property_count: 15
  slug: growthbook-learnings
- name: log
  property_count: 6
  slug: growthbook-log
- name: Member
  property_count: 13
  slug: growthbook-member
- name: metadata
  property_count: 0
  slug: growthbook-metadata
- name: MetricAnalysis
  property_count: 3
  slug: growthbook-metric-analysis
- name: MetricGroup
  property_count: 12
  slug: growthbook-metric-group
- name: Metric
  property_count: 17
  slug: growthbook-metric
- name: MetricUsage
  property_count: 4
  slug: growthbook-metric-usage
- name: metrics
  property_count: 3
  slug: growthbook-metrics
- name: NamespaceExperimentMember
  property_count: 5
  slug: growthbook-namespace-experiment-member
- name: Namespace
  property_count: 7
  slug: growthbook-namespace
- name: nodes
  property_count: 10
  slug: growthbook-nodes
- name: Organization
  property_count: 5
  slug: growthbook-organization
- name: PaginationFields
  property_count: 6
  slug: growthbook-pagination-fields
- name: Population
  property_count: 11
  slug: growthbook-population
- name: Project
  property_count: 11
  slug: growthbook-project
- name: Query
  property_count: 12
  slug: growthbook-query
- name: RampSchedule
  property_count: 32
  slug: growthbook-ramp-schedule
- name: RampScheduleTemplate
  property_count: 10
  slug: growthbook-ramp-schedule-template
- name: Report
  property_count: 18
  slug: growthbook-report
- name: RequireReviewRuleInput
  property_count: 9
  slug: growthbook-require-review-rule-input
- name: RequireReviewRule
  property_count: 9
  slug: growthbook-require-review-rule
- name: result
  property_count: 7
  slug: growthbook-result
- name: results
  property_count: 5
  slug: growthbook-results
- name: RevisionIdRef
  property_count: 2
  slug: growthbook-revision-id-ref
- name: Safe_Rollout_Rule
  property_count: 14
  slug: growthbook-safe-rollout-rule
- name: SavedGroupApprovalRule
  property_count: 7
  slug: growthbook-saved-group-approval-rule
- name: SavedGroupReferenceResource
  property_count: 3
  slug: growthbook-saved-group-reference-resource
- name: SavedGroupRevisionRef
  property_count: 3
  slug: growthbook-saved-group-revision-ref
- name: SavedGroupRevision
  property_count: 27
  slug: growthbook-saved-group-revision
- name: SavedGroup
  property_count: 14
  slug: growthbook-saved-group
- name: savedGroups
  property_count: 3
  slug: growthbook-saved-groups
- name: ScheduledStopPlan
  property_count: 4
  slug: growthbook-scheduled-stop-plan
- name: SdkConnection
  property_count: 33
  slug: growthbook-sdk-connection
- name: Segment
  property_count: 15
  slug: growthbook-segment
- name: Settings
  property_count: 44
  slug: growthbook-settings
- name: snapshot
  property_count: 3
  slug: growthbook-snapshot
- name: snapshots
  property_count: 7
  slug: growthbook-snapshots
- name: startActions
  property_count: 3
  slug: growthbook-start-actions
- name: steps
  property_count: 5
  slug: growthbook-steps
- name: suppressed
  property_count: 2
  slug: growthbook-suppressed
- name: tables
  property_count: 4
  slug: growthbook-tables
- name: TargetingReviewRule
  property_count: 2
  slug: growthbook-targeting-review-rule
- name: Targeting_Rule
  property_count: 15
  slug: growthbook-targeting-rule
- name: Team
  property_count: 14
  slug: growthbook-team
- name: updatedMember
  property_count: 6
  slug: growthbook-updated-member
- name: values
  property_count: 0
  slug: growthbook-values
- name: versions
  property_count: 6
  slug: growthbook-versions
- name: VisualChangeset
  property_count: 6
  slug: growthbook-visual-changeset
- name: VisualEditorCbExperimentStub
  property_count: 9
  slug: growthbook-visual-editor-cb-experiment-stub
jsonld:
- class_count: 120
  name: Growthbook Context
  property_count: 487
  slug: growthbook-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.growthbook.io over HTTP.
  name: GrowthBook MCP Server
  slug: growthbook
modified: '2026-05-19'
name: GrowthBook
nav: Providers
network: true
overview: 'GrowthBook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including AnalyticsExplorations API, Archetypes API, Attributes API, and 48 more. Tagged areas include Feature Flags, Experimentation, Open Source, A/B Testing, and Analytics.


  The GrowthBook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GrowthBook''s developer surface includes support, pricing, getting-started guide, changelog, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: GrowthBook Plans Pricing
  plan_count: 1
  slug: growthbook-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: GrowthBook Rate Limits
  slug: growthbook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GrowthBook API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 9
  slug: growthbook-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 53.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.23
  coverage:
    artifact_dirs: 34
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 52.8
    discoverability: 76.7
    operational_transparency: 33.3
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 51
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/growthbook/growthbook-2026-06-20T182422.png
security:
- kind: authentication
  name: GrowthBook Authentication
  slug: growthbook-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: GrowthBook Domain Security
  slug: growthbook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GrowthBook Trust Center
  slug: growthbook-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: feature-management
  slug: growthbook-feature-management
  url: https://artifacts.apis.io/growthbook/skills/growthbook-feature-management.md
slug: growthbook
tags:
- Feature Flags
- Experimentation
- Open Source
- A/B Testing
- Analytics
website: https://www.growthbook.io/
---
